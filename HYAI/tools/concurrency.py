# SPDX-License-Identifier: GPL-3.0-only
"""Обнаружение слоёв параллельности для HYAI.

Скрипт не задаёт нормы и не запускает задачи: он только собирает факты о
текущей среде, чтобы агент не переизобретал одно и то же. Выход — JSON.

Подкоманды:
  hardware    — локальные пределы CPU/памяти/процессов (слой 1).
  providers   — список провайдеров/моделей агентской инфраструктуры (слой 2).
  effective   — расчёт итогового предела по слоям и ограничению пользователя.

Примеры:
  python HYAI/tools/concurrency.py hardware
  python HYAI/tools/concurrency.py providers
  python HYAI/tools/concurrency.py effective --hardware-cap 16 --agent-cap 8 --provider-cap 4 --user-cap 4
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def _hardware() -> dict[str, Any]:
    cpu = os.cpu_count() or 1
    affinity = None
    try:
        affinity = sorted(os.sched_getaffinity(0))
    except (AttributeError, OSError):
        affinity = None

    memory_total_mb = None
    memory_available_mb = None
    try:
        import psutil  # type: ignore

        vm = psutil.virtual_memory()
        memory_total_mb = int(vm.total / (1024 * 1024))
        memory_available_mb = int(vm.available / (1024 * 1024))
    except Exception:
        pass

    rlimits = {}
    try:
        import resource

        for name, const in (("nofile", "RLIMIT_NOFILE"), ("nproc", "RLIMIT_NPROC")):
            if hasattr(resource, const):
                soft, hard = resource.getrlimit(getattr(resource, const))
                rlimits[name] = {"soft": soft, "hard": hard}
    except Exception:
        pass

    cap = len(affinity) if affinity else cpu
    notes = [
        "hardware cap — верхняя граница локальных процессов/потоков, а не число задач HYAI.",
        "Если среда контейнера/VM ограничивает CPU, os.cpu_count() может быть больше реального лимита.",
    ]
    if affinity is None:
        notes.append("os.sched_getaffinity недоступен на этой платформе; использован os.cpu_count().")

    return {
        "os": sys.platform,
        "cpu_count": cpu,
        "sched_affinity": affinity,
        "memory_total_mb": memory_total_mb,
        "memory_available_mb": memory_available_mb,
        "rlimits": rlimits,
        "recommended_hardware_cap": cap,
        "notes": notes,
    }


def _providers() -> dict[str, Any]:
    providers: dict[str, set[str]] = {}
    sources: list[str] = []

    config_paths = [
        Path.home() / ".config" / "opencode" / "opencode.json",
        Path.cwd() / ".opencode" / "opencode.json",
        Path.cwd() / "opencode.json",
    ]
    for cfg_path in config_paths:
        if not cfg_path.exists():
            continue
        try:
            import json as _json

            data = _json.loads(cfg_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        prov = data.get("provider") if isinstance(data, dict) else None
        if isinstance(prov, dict):
            for name, info in prov.items():
                models = set()
                if isinstance(info, dict):
                    for model_name in (info.get("models") or {}).keys() if isinstance(info.get("models"), dict) else []:
                        models.add(str(model_name))
                providers.setdefault(str(name), set()).update(models)
            sources.append(str(cfg_path))
        mcp = ((data.get("mcp") or {}).get("servers") if isinstance(data, dict) else None)
        if isinstance(mcp, dict) and mcp:
            sources.append(f"{cfg_path} (mcp servers: {len(mcp)})")

    exe = shutil.which("opencode")
    cli_models: list[str] = []
    if exe:
        try:
            result = subprocess.run(
                [exe, "models"],
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            if result.returncode == 0:
                cli_models = [line.strip() for line in result.stdout.splitlines() if line.strip()]
                sources.append("opencode models")
        except Exception as exc:
            sources.append(f"opencode models failed: {exc}")

    for model in cli_models:
        if "/" in model:
            provider, model_name = model.split("/", 1)
            providers.setdefault(provider, set()).add(model_name)
        else:
            providers.setdefault("unknown", set()).add(model)

    return {
        "providers": [
            {"name": name, "models": sorted(models), "model_count": len(models)}
            for name, models in sorted(providers.items())
        ],
        "provider_count": len(providers),
        "model_count": sum(len(m) for m in providers.values()),
        "sources": sources,
        "notes": [
            "Скрипт перечисляет провайдеров/модели, но не знает их лимиты параллельности.",
            "Лимиты нужно найти по документации провайдера и зафиксировать отдельно (user override или отчёт).",
        ],
    }


def _effective(args: argparse.Namespace) -> dict[str, Any]:
    layers: dict[str, int | None] = {
        "hardware": args.hardware_cap,
        "agent_runtime": args.agent_cap,
        "provider": args.provider_cap,
        "user": args.user_cap,
    }
    present = {k: v for k, v in layers.items() if v is not None}
    if present:
        effective = min(present.values())
        limiting = min(present, key=lambda k: present[k])
    else:
        effective = None
        limiting = None
    return {
        "layers": layers,
        "effective_cap": effective,
        "limiting_layer": limiting,
        "notes": [
            "Итоговый предел — минимум из известных слоёв.",
            "Если какой-то слой неизвестен, его нужно определить до параллельного запуска, а не молча игнорировать.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Обнаружение слоёв параллельности HYAI")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("hardware", help="Локальные пределы CPU/памяти/процессов")
    sub.add_parser("providers", help="Провайдеры и модели агентской инфраструктуры")
    eff = sub.add_parser("effective", help="Расчёт итогового предела")
    eff.add_argument("--hardware-cap", type=int, default=None)
    eff.add_argument("--agent-cap", type=int, default=None)
    eff.add_argument("--provider-cap", type=int, default=None)
    eff.add_argument("--user-cap", type=int, default=None)

    args = parser.parse_args()
    if args.command == "hardware":
        payload = _hardware()
    elif args.command == "providers":
        payload = _providers()
    else:
        payload = _effective(args)

    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
