"""Snapshot cache. Stores normalized snapshots; account snapshots are not persisted by default."""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .schema import ProviderSnapshot


def default_cache_dir() -> Path:
    # Inside repo temp-ish location; caller may override.
    return Path('.cache/llm_pricing')


def cache_path(cache_dir: Path | str, provider: str, kind: str) -> Path:
    d = Path(cache_dir)
    return d / f"{provider}-{kind}.json"


def save_snapshot(snapshot: ProviderSnapshot, cache_dir: Path | str, include_account: bool = False) -> Path:
    path = cache_path(cache_dir, snapshot.provider, snapshot.kind)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = snapshot.to_dict()
    if not include_account:
        data.pop('account', None)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return path


def load_snapshot(path: Path | str) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding='utf-8'))
