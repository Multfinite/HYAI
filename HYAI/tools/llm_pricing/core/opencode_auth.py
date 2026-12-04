"""Resolve provider credentials from OpenCode auth store.

Secrets are loaded in-memory only, returned as AuthContext, and must never be logged or persisted.
"""

from __future__ import annotations

import json
import subprocess
from typing import Any

from ..adapters.base import AuthContext

# Map our provider name -> possible OpenCode integration labels/ids
PROVIDER_MATCHES = {
    'opencode': {'opencode'},
    'commandcode': {'commandcode', 'command-code', 'command code'},
    'nanogpt': {'nano-gpt', 'nanogpt', 'nano gpt'},
}


def _load_export() -> list[dict[str, Any]]:
    raw = subprocess.check_output('opencode auth export', shell=True, text=True, encoding='utf-8', errors='replace')
    data = json.loads(raw)
    if not isinstance(data, list):
        raise ValueError('unexpected opencode auth export format')
    return [x for x in data if isinstance(x, dict)]


def resolve_from_opencode_auth(provider: str) -> AuthContext | None:
    """Return AuthContext for provider from `opencode auth export`, or None if not found.

    Never prints or persists secrets.
    """
    matches = PROVIDER_MATCHES.get(provider, {provider.lower()})
    items = _load_export()
    for item in items:
        label = str(item.get('label', '')).lower()
        iid = str(item.get('integrationID', '')).lower()
        if label in matches or iid in matches or any(m in label or m in iid for m in matches):
            value = item.get('value') or {}
            if not isinstance(value, dict):
                continue
            vtype = str(value.get('type', '')).lower()
            key = value.get('key')
            token = value.get('token')
            if vtype == 'api' and isinstance(key, str) and key:
                return AuthContext(api_key=key)
            if vtype in {'bearer', 'token'} and isinstance((token or key), str):
                return AuthContext(bearer_token=str(token or key))
            if isinstance(key, str) and key:
                return AuthContext(api_key=key)
    return None
