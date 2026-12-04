"""Command Code adapter. Public plan facts + optional authenticated usage attempt."""

from __future__ import annotations

import json
import urllib.request

from ..core.models_dev import model_cards_from_models_dev
from ..core.schema import (
    AccountSnapshot, Allowance, Money, Plan, PlanRule, ProviderSnapshot, Quantity, SourceRef, UsageWindow, utc_now_iso,
)
from .base import AuthContext


def _get_json(url: str, auth: AuthContext | None = None) -> dict | list:
    headers = {'Accept': 'application/json', 'User-Agent': 'HYAI-llm-pricing/0.1'}
    if auth:
        token = auth.bearer_token or auth.api_key
        if token:
            headers['Authorization'] = f'Bearer {token}'
            headers['x-api-key'] = token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:  # nosec - fixed endpoint candidates
        return json.loads(resp.read().decode('utf-8', errors='replace'))


class CommandCodeAdapter:
    provider = 'commandcode'

    def fetch_public_catalog(self) -> ProviderSnapshot:
        fetched_at = utc_now_iso()
        src = SourceRef(kind='official_docs', url='https://commandcode.ai/docs/resources/pricing-limits', title='Command Code pricing limits', accessed_at=fetched_at)
        plans = [
            Plan(id='commandcode-go', name='GO', provider=self.provider, price=Money(10.0, 'USD', 'usd_per_month', period='month', source=src), billing_period='month', overage_mode='on_demand_credits',
                 allowances=[
                     Allowance(id='cc-go-monthly', scope='plan', metric='credits_usd', limit=Quantity(10.0, 'usd_credits'), period='billing_month', reset_rule='billing_period', shared_pool=True, source=src),
                     Allowance(id='cc-go-5h', scope='plan', metric='credits_usd', period='rolling_5h', reset_rule='rolling', shared_pool=True, source=src, unknown_reason='rolling_allowance_amount_dynamic'),
                     Allowance(id='cc-go-weekly', scope='plan', metric='credits_usd', period='rolling_weekly', reset_rule='rolling', shared_pool=True, source=src, unknown_reason='rolling_allowance_amount_dynamic'),
                 ],
                 rules=[PlanRule(id='cc-ondemand-first', kind='overage_order', value='on_demand_first_when_window_exceeded', source=src)], source=src),
            Plan(id='commandcode-goat', name='GOAT', provider=self.provider, price=Money(40.0, 'USD', 'usd_per_month', period='month', source=src), billing_period='month', overage_mode='on_demand_credits',
                 allowances=[Allowance(id='cc-goat-monthly', scope='plan', metric='credits_usd', limit=Quantity(40.0, 'usd_credits'), period='billing_month', reset_rule='billing_period', shared_pool=True, source=src)], source=src),
            Plan(id='commandcode-pro', name='PRO', provider=self.provider, price=Money(200.0, 'USD', 'usd_per_month', period='month', source=src), billing_period='month', overage_mode='on_demand_credits',
                 allowances=[Allowance(id='cc-pro-monthly', scope='plan', metric='credits_usd', limit=Quantity(200.0, 'usd_credits'), period='billing_month', reset_rule='billing_period', shared_pool=True, source=src)], source=src),
        ]
        models: list[ModelRateCard] = []
        warnings = ['Command Code rolling windows/per-model allowance amounts may require authenticated API.']
        unknowns = ['authenticated_usage_endpoint_unverified']
        try:
            models = model_cards_from_models_dev(self.provider)
        except Exception as e:
            warnings.append(f'models_dev_fetch_failed:{type(e).__name__}')
        return ProviderSnapshot(provider=self.provider, fetched_at=fetched_at, plans=plans, models=models,
                                sources=[src, SourceRef(kind='official_api', url='https://models.dev/api.json', title='models.dev:commandcode', accessed_at=fetched_at)],
                                warnings=warnings, unknown_reasons=unknowns)

    def fetch_account_snapshot(self, auth: AuthContext) -> AccountSnapshot:
        fetched_at = utc_now_iso()
        candidates = [
            'https://commandcode.ai/api/v1/usage',
            'https://commandcode.ai/api/usage',
            'https://commandcode.ai/api/v1/account/usage',
        ]
        if not (auth.api_key or auth.bearer_token or auth.headers):
            src = SourceRef(kind='official_api', url=candidates[0], title='Command Code usage endpoint candidate', accessed_at=fetched_at)
            return AccountSnapshot(provider=self.provider, fetched_at=fetched_at, sources=[src], warnings=['auth_required'], unknown_reasons=['auth_required'])
        errors = []
        for url in candidates:
            src = SourceRef(kind='official_api', url=url, title='Command Code usage endpoint candidate', accessed_at=fetched_at)
            try:
                data = _get_json(url, auth)
                # Best-effort: do not guess; report shape seen as unknown mapping.
                return AccountSnapshot(provider=self.provider, fetched_at=fetched_at, sources=[src], warnings=['usage_shape_unrecognized'], unknown_reasons=['usage_shape_unrecognized'], raw_ref='live_response_omitted')
            except Exception as e:
                errors.append(f'{url}:{type(e).__name__}')
        src = SourceRef(kind='official_api', url=candidates[0], title='Command Code usage endpoint candidate', accessed_at=fetched_at)
        return AccountSnapshot(provider=self.provider, fetched_at=fetched_at, sources=[src], warnings=['account_fetch_failed'] + errors, unknown_reasons=['authenticated_usage_endpoint_unverified'])
