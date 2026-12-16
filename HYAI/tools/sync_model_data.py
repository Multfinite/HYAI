#!/usr/bin/env python3
"""Синхронизация цен LLM-моделей: OpenRouter → HYAI/meta/reference/llm-pricing.yaml.

Пороги классов стоимости не зашиты в код: они читаются из HYAI/meta/models/routing.yaml.
Канонический список моделей — llm-models-canonical.yaml; оси классификации не дублируются.
Сеть недоступна или модель не найдена — существующая запись сохраняется, цена остаётся null.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import urllib.request
from pathlib import Path

import yaml

HYAI_ROOT = Path(__file__).resolve().parent.parent
REFERENCE = HYAI_ROOT / "meta" / "reference"
PRICING = REFERENCE / "llm-pricing.yaml"
CLASSIFICATION = REFERENCE / "llm-classification.yaml"
CANONICAL = REFERENCE / "llm-models-canonical.yaml"
ROUTING = HYAI_ROOT / "meta" / "models" / "routing.yaml"
OPENROUTER_URL = "https://openrouter.ai/api/v1/models"
FIELDS = ("input_per_1m_usd", "output_per_1m_usd", "cached_input_per_1m_usd",
          "cost_class", "source", "checked_at", "notes")
KEY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def load_yaml(path: Path) -> dict:
    if not path.exists():
        return {}
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def canonical_models() -> list[str]:
    return [str(item) for item in (load_yaml(CANONICAL).get("models") or [])]


def load_pricing() -> dict:
    return dict(load_yaml(PRICING).get("models") or {})


def load_routing() -> dict:
    return load_yaml(ROUTING)


def empty_entry() -> dict:
    return {field: None for field in FIELDS}


def cost_class(input_price, output_price, routing: dict):
    """Первый класс из routing.yaml, чьи пороги покрывают цену; high — без верхних порогов."""
    if input_price is None or output_price is None:
        return None
    for name, cfg in (routing.get("cost_classes") or {}).items():
        limits = (cfg or {}).get("price_range_usd_per_1m") or {}
        input_max, output_max = limits.get("input_max"), limits.get("output_max")
        if (input_max is None or input_price <= float(input_max)) and (
                output_max is None or output_price <= float(output_max)):
            return str(name)
    return "high"


def fetch_openrouter(timeout: int = 20) -> dict:
    request = urllib.request.Request(OPENROUTER_URL, headers={"User-Agent": "HYAI-sync-model-data"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def normalize(name: str) -> str:
    return str(name).strip().lower().replace("_", "-")


def index_openrouter(payload: dict) -> dict:
    index: dict[str, dict] = {}
    # Не-free варианты индексируются первыми: иначе бесплатный дубль имени даст цену 0.
    items = sorted(payload.get("data") or [], key=lambda item: ":free" in str(item.get("id") or ""))
    for item in items:
        ident = str(item.get("id") or "")
        for key in (normalize(ident), normalize(ident.rsplit("/", 1)[-1])):
            if key:
                index.setdefault(key, item)
    return index


def per_million(value) -> float | None:
    try:
        return round(float(value) * 1_000_000, 6)
    except (TypeError, ValueError):
        return None


def prices_from(item: dict) -> dict:
    pricing = item.get("pricing") or {}
    return {
        "input_per_1m_usd": per_million(pricing.get("prompt")),
        "output_per_1m_usd": per_million(pricing.get("completion")),
        "cached_input_per_1m_usd": per_million(pricing.get("input_cache_read")),
    }


def yaml_scalar(value) -> str:
    if value is None:
        return "null"
    if isinstance(value, (int, float)):
        return json.dumps(value)
    return json.dumps(str(value), ensure_ascii=False)


def yaml_key(name: str) -> str:
    return name if KEY_RE.match(name) else json.dumps(name, ensure_ascii=False)


def dump_pricing(models: dict, updated: str) -> str:
    lines = [
        "id: meta.reference.llm-pricing",
        'title: "Цены LLM-моделей за 1M токенов"',
        "type: reference",
        "status: review",
        "authority: none",
        "visibility: internal",
        f'updated: "{updated}"',
        'source: "OpenRouter API + снимок владельца; HYAI/tools/sync_model_data.py"',
        "provenance:",
        "  request: \"[А] пользователь, 2026-12-16 — единый справочник цен для всех моделей canonical-списка\"",
        "  prices: \"[В] sync_model_data.py (OpenRouter) и снимок владельца 2026-12-16; null = цена неизвестна\"",
        "  classes: \"[И] HYAI/meta/models/routing.yaml, раздел cost_classes\"",
        "# Одна запись на каждую модель canonical-списка; cost_class: null допустим, пока цена неизвестна.",
        "models:",
    ]
    for name, entry in models.items():
        lines.append(f"  {yaml_key(name)}:")
        for field in FIELDS:
            lines.append(f"    {field}: {yaml_scalar((entry or {}).get(field))}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Синхронизация цен моделей")
    parser.add_argument("--dry-run", action="store_true", help="не писать файл")
    parser.add_argument("--force", action="store_true", help="перезаписать существующие цены")
    args = parser.parse_args()

    models = canonical_models()
    if not models:
        print(f"нет списка моделей: {CANONICAL}", file=sys.stderr)
        return 2
    routing = load_routing()
    existing = load_pricing()
    today = dt.date.today().isoformat()

    payload = index = {}
    offline = None
    try:
        payload = fetch_openrouter()
        index = index_openrouter(payload)
    except Exception as error:  # сеть недоступна — не повод терять данные
        offline = str(error)

    result: dict[str, dict] = {}
    updated = kept = unknown = 0
    for name in models:
        entry = dict(empty_entry())
        entry.update({k: v for k, v in (existing.get(name) or {}).items() if k in FIELDS})
        match = index.get(normalize(name))
        if match:
            prices = prices_from(match)
            if args.force or entry.get("input_per_1m_usd") is None:
                entry.update(prices)
                entry["cost_class"] = cost_class(prices["input_per_1m_usd"],
                                                 prices["output_per_1m_usd"], routing)
                entry["source"] = f"openrouter:{match.get('id')}"
                entry["checked_at"] = today
                updated += 1
            else:
                kept += 1
        elif entry.get("input_per_1m_usd") is None:
            unknown += 1
        result[name] = entry

    # Записи вне canonical-списка не удаляются: это ручные дополнения.
    for name, entry in existing.items():
        result.setdefault(name, entry)

    nulls = sum(1 for entry in result.values() if entry.get("input_per_1m_usd") is None)
    if offline:
        print(f"OpenRouter недоступен ({offline}); цены не обновлены, файл сохранён как есть.")
    if not args.dry_run:
        PRICING.write_text(dump_pricing(result, today), encoding="utf-8")
    print(f"моделей: {len(result)}; обновлено: {updated}; сохранено: {kept}; "
          f"без цены: {nulls}; не найдено в OpenRouter: {unknown}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
