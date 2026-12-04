"""NanoGPT adapter. Uses public pricing page facts and optional authenticated API calls."""

from __future__ import annotations

import json
import urllib.request

from ..core.models_dev import model_cards_from_models_dev
from ..core.schema import (
    AccountSnapshot, Allowance, ModelRateCard, Money, Plan, PlanRule, ProviderSnapshot, Quantity, SourceRef, UsageWindow, utc_now_iso,
)
from .base import AuthContext


def _get_json(url: str, auth: AuthContext | None = None) -> dict | list:
    headers = {'Accept': 'application/json', 'User-Agent': 'HYAI-llm-pricing/0.1'}
    if auth:
        if auth.bearer_token:
            headers['Authorization'] = f'Bearer {auth.bearer_token}'
        elif auth.api_key:
            headers['Authorization'] = f'Bearer {auth.api_key}'
            headers['x-api-key'] = auth.api_key
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:  # nosec - URLs are fixed official endpoints
        return json.loads(resp.read().decode('utf-8', errors='replace'))


class NanoGPTAdapter:
    provider = 'nanogpt'

    def fetch_public_catalog(self) -> ProviderSnapshot:
        fetched_at = utc_now_iso()
        src = SourceRef(kind='official_page', url='https://nano-gpt.com/pricing', title='NanoGPT pricing', accessed_at=fetched_at)
        src_models = SourceRef(kind='official_api', url='https://nano-gpt.com/api/v1/models?detailed=true', title='NanoGPT models endpoint', accessed_at=fetched_at)
        plan = Plan(
            id='nanogpt-pro',
            name='Pro',
            provider=self.provider,
            price=Money(12.0, 'USD', 'usd_per_month', period='month', source=src),
            billing_period='month',
            overage_mode='payg_balance',
            allowances=[
                Allowance(id='nanogpt-pro-input-weekly', scope='plan', metric='input_tokens', limit=Quantity(60_000_000, 'tokens'), period='rolling_weekly', reset_rule='calendar', shared_pool=True, source=src, notes=['Cached input counts in full.']),
                Allowance(id='nanogpt-pro-images-daily', scope='feature', metric='images', limit=Quantity(100, 'images_per_day'), period='daily', reset_rule='calendar', shared_pool=True, source=src, applies_to=['image-models-4']),
            ],
            rules=[
                PlanRule(id='nanogpt-cached-input-full', kind='quota_counting', value='cached_input_counts_in_full', source=src),
                PlanRule(id='nanogpt-output-free', kind='quota_counting', value='output_free_on_included_open_source_models', source=src),
                PlanRule(id='nanogpt-excluded-billed', kind='overage', value='excluded_features_billed_from_balance', source=src),
                PlanRule(id='nanogpt-discount', kind='discount', value='5_percent_discount_eligible_paid_text', source=src),
            ],
            source=src,
            unknown_reasons=['included_model_eligibility_not_machine_readable', 'image_reset_rule_needs_confirmation'],
        )
        models: list[ModelRateCard] = []
        warnings = []
        unknowns = []
        try:
            models = model_cards_from_models_dev(self.provider)
        except Exception as e:
            warnings.append(f'models_dev_fetch_failed:{type(e).__name__}')
        # fallback to NanoGPT direct API for fields not in models.dev (best effort)
        if not models:
            try:
                data = _get_json('https://nano-gpt.com/api/v1/models?detailed=true')
                items = data.get('data', data) if isinstance(data, dict) else data
                if isinstance(items, list):
                    for item in items:
                        if not isinstance(item, dict):
                            continue
                        mid = str(item.get('id') or item.get('model') or item.get('name') or '').strip()
                        if not mid:
                            continue
                        pricing = item.get('pricing') or item.get('cost') or {}
                        if not isinstance(pricing, dict):
                            pricing = {}
                        def pm(key, unit):
                            v = pricing.get(key)
                            try:
                                return Money(float(v), 'USD', unit, source=src_models) if v is not None else None
                            except Exception:
                                return None
                        ctx = item.get('context_length') or item.get('context_window') or item.get('max_context')
                        try:
                            ctx = int(ctx) if ctx is not None else None
                        except Exception:
                            ctx = None
                        models.append(ModelRateCard(
                            id=mid, provider=self.provider, name=str(item.get('name') or mid), context_window=ctx,
                            input_price=pm('prompt', 'usd_per_million_input_tokens') or pm('input', 'usd_per_million_input_tokens'),
                            output_price=pm('completion', 'usd_per_million_output_tokens') or pm('output', 'usd_per_million_output_tokens'),
                            request_price=pm('request', 'usd_per_request'), image_price=pm('image', 'usd_per_image'),
                            source=src_models, unknown_reasons=[], notes=['NanoGPT direct API pricing units treated as reported; verify before billing decisions.'],
                        ))
            except Exception as e:
                warnings.append(f'nanogpt_api_fetch_failed:{type(e).__name__}')
                unknowns.append('model_catalog_not_loaded')
        return ProviderSnapshot(provider=self.provider, fetched_at=fetched_at, plans=[plan], models=models,
                                sources=[src, src_models, SourceRef(kind='official_api', url='https://models.dev/api.json', title='models.dev:nano-gpt', accessed_at=fetched_at)],
                                warnings=warnings, unknown_reasons=unknowns)

    def fetch_account_snapshot(self, auth: AuthContext) -> AccountSnapshot:
        fetched_at = utc_now_iso()
        src = SourceRef(kind='official_api', url='https://nano-gpt.com/api/check-balance', title='NanoGPT check balance', accessed_at=fetched_at)
        if not (auth.api_key or auth.bearer_token or auth.headers):
            return AccountSnapshot(provider=self.provider, fetched_at=fetched_at, sources=[src], warnings=['auth_required'], unknown_reasons=['auth_required'])
        try:
            data = _get_json('https://nano-gpt.com/api/check-balance', auth)
            bal = None
            if isinstance(data, dict):
                for k in ('balance', 'usd_balance', 'credits', 'remaining'):
                    v = data.get(k)
                    if isinstance(v, (int, float)):
                        bal = Money(float(v), 'USD', 'account_balance_usd', source=src)
                        break
            warnings = [] if bal else ['balance_field_not_recognized']
            return AccountSnapshot(provider=self.provider, fetched_at=fetched_at, balance=bal, sources=[src], warnings=warnings, unknown_reasons=[] if bal else ['balance_field_not_recognized'])
        except Exception as e:
            return AccountSnapshot(provider=self.provider, fetched_at=fetched_at, sources=[src], warnings=[f'account_fetch_failed:{type(e).__name__}'], unknown_reasons=['account_fetch_failed'])
