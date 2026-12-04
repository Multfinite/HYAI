"""Fetch model pricing from models.dev (public aggregated catalog).

Used as best-effort public source for model rate cards; source is recorded in output.
"""

from __future__ import annotations

import json
import urllib.request
from typing import Any

from .schema import ModelRateCard, Money, SourceRef, utc_now_iso

MODELS_DEV_URL = 'https://models.dev/api.json'
PROVIDER_KEY = {
    'opencode': 'opencode',
    'commandcode': 'commandcode',
    'nanogpt': 'nano-gpt',
}


def fetch_models_dev() -> dict[str, Any]:
    req = urllib.request.Request(MODELS_DEV_URL, headers={'User-Agent': 'HYAI-llm-pricing/0.1', 'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=40) as resp:  # nosec - fixed public URL
        return json.loads(resp.read().decode('utf-8', errors='replace'))


def _money(amount: Any, unit: str, source: SourceRef) -> Money | None:
    try:
        if amount is None:
            return None
        return Money(amount=float(amount), currency='USD', unit=unit, source=source)
    except Exception:
        return None


def model_cards_from_models_dev(provider: str, data: dict[str, Any] | None = None) -> list[ModelRateCard]:
    data = data or fetch_models_dev()
    key = PROVIDER_KEY.get(provider, provider)
    prov = data.get(key) or {}
    models = prov.get('models') or {}
    fetched_at = utc_now_iso()
    src = SourceRef(kind='official_api', url=MODELS_DEV_URL, title=f'models.dev:{key}', accessed_at=fetched_at)
    cards: list[ModelRateCard] = []
    if isinstance(models, dict):
        items = models.values()
    elif isinstance(models, list):
        items = models
    else:
        items = []
    for m in items:
        if not isinstance(m, dict):
            continue
        mid = str(m.get('id') or m.get('name') or '').strip()
        if not mid:
            continue
        cost = m.get('cost') or {}
        limit = m.get('limit') or {}
        tiers = cost.get('tiers') if isinstance(cost, dict) else None
        long_in = long_out = long_rd = long_wr = None
        threshold = None
        if isinstance(tiers, list):
            for t in tiers:
                if not isinstance(t, dict):
                    continue
                tier = t.get('tier') or {}
                if isinstance(tier, dict) and tier.get('type') == 'context' and tier.get('size'):
                    try:
                        threshold = int(tier.get('size'))
                    except Exception:
                        pass
                    long_in = _money(t.get('input'), 'usd_per_million_input_tokens', src)
                    long_out = _money(t.get('output'), 'usd_per_million_output_tokens', src)
                    long_rd = _money(t.get('cache_read'), 'usd_per_million_cache_read_tokens', src)
                    long_wr = _money(t.get('cache_write'), 'usd_per_million_cache_write_tokens', src)
                    break
        ctx = limit.get('context') if isinstance(limit, dict) else None
        try:
            ctx = int(ctx) if ctx is not None else None
        except Exception:
            ctx = None
        cards.append(ModelRateCard(
            id=mid,
            provider=provider,  # type: ignore[arg-type]
            name=str(m.get('name') or mid),
            context_window=ctx,
            thinking_levels=[],
            input_price=_money(cost.get('input'), 'usd_per_million_input_tokens', src) if isinstance(cost, dict) else None,
            output_price=_money(cost.get('output'), 'usd_per_million_output_tokens', src) if isinstance(cost, dict) else None,
            cache_read_price=_money(cost.get('cache_read'), 'usd_per_million_cache_read_tokens', src) if isinstance(cost, dict) else None,
            cache_write_price=_money(cost.get('cache_write'), 'usd_per_million_cache_write_tokens', src) if isinstance(cost, dict) else None,
            long_context_threshold_tokens=threshold,
            long_context_input_price=long_in,
            long_context_output_price=long_out,
            subscription_effect='unknown',
            source=src,
            notes=['Pricing units from models.dev: USD per million tokens unless otherwise noted by source.'],
        ))
    return cards
