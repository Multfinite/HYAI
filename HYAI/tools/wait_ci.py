#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Подписка на завершение GitHub Actions run без фиксированного ожидания.

Правило `HYAI-INT-32`: если среда даёт штатный watcher (`gh run watch`,
событие MCP, callback) — используется он. Если штатного watcher'а нет,
применяется этот инструмент: короткий опрос до смены состояния и немедленный
выход при завершении. Фиксированный `sleep` на предполагаемую длительность
внешнего процесса запрещён.

    python3 HYAI/tools/wait_ci.py --repo Multfinite/FlowPlant-Emulator 47096496519

Коды возврата: 0 - run успешен, 1 - run завершился неуспешно, 2 - таймаут,
ошибка API или неверные аргументы.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from typing import Any

API = "https://api.github.com"
DEFAULT_INTERVAL = 15.0
DEFAULT_TIMEOUT = 2700.0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Ждать завершения GitHub Actions run и выйти сразу после финиша")
    parser.add_argument("run_id", type=int, help="id run из URL /actions/runs/<id>")
    parser.add_argument("--repo", required=True, help="GitHub-репозиторий: owner/name")
    parser.add_argument("--interval", type=float, default=DEFAULT_INTERVAL,
                        help=f"интервал опроса, с (по умолчанию {DEFAULT_INTERVAL:g})")
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT,
                        help=f"предел ожидания, с (по умолчанию {DEFAULT_TIMEOUT:g})")
    parser.add_argument("--token", default=None,
                        help="GitHub token; иначе GITHUB_TOKEN/GH_TOKEN/git credential")
    return parser


def credential(explicit: str | None = None) -> str:
    """Токен без вывода значения: явный, из окружения или git credential."""
    if explicit:
        return explicit
    for name in ("GITHUB_TOKEN", "GH_TOKEN"):
        value = os.environ.get(name)
        if value:
            return value
    try:
        proc = subprocess.run(
            ["git", "credential", "fill"],
            input="protocol=https\nhost=github.com\n\n",
            capture_output=True, text=True)
    except OSError:
        return ""
    if proc.returncode != 0:
        return ""
    for line in proc.stdout.splitlines():
        if line.startswith("password="):
            return line.split("=", 1)[1]
    return ""


def api(repo: str, path: str, token: str, timeout: float = 25.0) -> tuple[int, dict[str, Any]]:
    request = urllib.request.Request(f"{API}/repos/{repo}{path}")
    if token:
        request.add_header("Authorization", "Bearer " + token)
    request.add_header("Accept", "application/vnd.github+json")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, json.loads(response.read().decode() or "{}")
    except urllib.error.HTTPError as error:
        try:
            payload = json.loads(error.read().decode() or "{}")
        except (ValueError, OSError):
            payload = {}
        return error.code, payload
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        return 0, {"message": str(error)}


def summary_lines(run: dict[str, Any], jobs: list[dict[str, Any]]) -> list[str]:
    """Строки итога: run, задания и шаги с их статусами."""
    lines = [f"run {run.get('id')}: {run.get('status')}/{run.get('conclusion')}"]
    if run.get("html_url"):
        lines.append(str(run["html_url"]))
    for job in jobs:
        lines.append(f"{job.get('name')}: {job.get('status')}/{job.get('conclusion')}")
        for step in job.get("steps") or []:
            lines.append(f"  {step.get('number')}: {step.get('name')} -> "
                         f"{step.get('status')}/{step.get('conclusion')}")
    return lines


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    token = credential(args.token)
    deadline = time.monotonic() + args.timeout
    seen: tuple[Any, Any] | None = None
    last_error = ""

    while True:
        status, run = api(args.repo, f"/actions/runs/{args.run_id}", token)
        if status == 200:
            state = (run.get("status"), run.get("conclusion"))
            if state != seen:
                print(f"{time.strftime('%H:%M:%S')} {state[0]}/{state[1]}", flush=True)
                seen = state
            if run.get("status") == "completed":
                _, payload = api(args.repo, f"/actions/runs/{args.run_id}/jobs?per_page=20",
                                 token)
                for line in summary_lines(run, payload.get("jobs") or []):
                    print(line, flush=True)
                return 0 if run.get("conclusion") == "success" else 1
        else:
            message = str(run.get("message") or f"HTTP {status}")
            if status in (401, 403, 404):
                print(f"GitHub API: {message}", file=sys.stderr)
                return 2
            if message != last_error:
                print(f"GitHub API: {message} (повторяю)", file=sys.stderr)
                last_error = message

        if time.monotonic() >= deadline:
            print(f"таймаут ожидания run {args.run_id}", file=sys.stderr)
            return 2
        time.sleep(max(1.0, args.interval))


if __name__ == "__main__":
    raise SystemExit(main())
