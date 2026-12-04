"""OpenCode adapter. Public Go plan facts + optional authenticated usage fetch."""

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
        if auth.bearer_token:
            headers['Authorization'] = f'Bearer {auth.bearer_token}'
        elif auth.api_key:
            headers['Authorization'] = f'Bearer {auth.api_key}'
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:  # nosec - fixed official endpoint
        return json.loads(resp.read().decode('utf-8', errors='replace'))


class OpenCodeAdapter:
    provider = 'opencode'

    def fetch_public_catalog(self) -> ProviderSnapshot:
        fetched_at = utc_now_iso()
        src_docs = SourceRef(kind='official_docs', url='https://opencode.ai/docs/console/go/', title='OpenCode Go docs', accessed_at=fetched_at)
        src_console = SourceRef(kind='official_console', url='https://opencode.ai/console/go', title='OpenCode Go console', accessed_at=fetched_at)
        plan = Plan(
            id='opencode-go',
            name='Go',
            provider=self.provider,
            overage_mode='extra_usage_balance',
            allowances=[
                Allowance(id='go-5h', scope='plan', metric='percent_allowance', limit=Quantity(20.0, 'percent'), period='rolling_5h', reset_rule='rolling', shared_pool=True, source=src_docs),
                Allowance(id='go-weekly', scope='plan', metric='percent_allowance', limit=Quantity(50.0, 'percent'), period='rolling_weekly', reset_rule='rolling', shared_pool=True, source=src_docs),
                Allowance(id='go-monthly', scope='plan', metric='percent_allowance', limit=Quantity(100.0, 'percent'), period='billing_month', reset_rule='billing_period', shared_pool=True, source=src_docs),
                Allowance(id='go-per-model-monthly', scope='model', metric='percent_allowance', period='billing_month', reset_rule='billing_period', shared_pool=False, source=src_docs, unknown_reason='per_model_limit_not_machine_readable'),
            ],
            rules=[
                PlanRule(id='go-extra-usage', kind='overage', value='extra_usage_balance', source=src_docs),
                PlanRule(id='go-usage-endpoint', kind='account_usage', value='/inference/go/v1/usage', source=src_docs),
            ],
            source=src_docs,
            notes=['Go has shared allowance windows and per-model monthly limit; exact burn per request may require usage endpoint.'],
            unknown_reasons=['model_membership_requires_catalog_or_runtime_check'],
        )
        models: list[ModelRateCard] = []
        warnings = []
        unknowns = []
        try:
            models = model_cards_from_models_dev(self.provider)
        except Exception as e:
            warnings.append(f'models_dev_fetch_failed:{type(e).__name__}')
            unknowns.append('model_rate_cards_not_loaded')
        if not models:
            warnings.append('No model rate cards loaded from models.dev for opencode; plan facts kept.')
        return ProviderSnapshot(provider=self.provider, fetched_at=fetched_at, plans=[plan], models=models, sources=[src_docs, src_console, SourceRef(kind='official_api', url='https://models.dev/api.json', title='models.dev:opencode', accessed_at=fetched_at)],
                                warnings=warnings, unknown_reasons=unknowns)

    def fetch_account_snapshot(self, auth: AuthContext) -> AccountSnapshot:
        fetched_at = utc_now_iso()
        src = SourceRef(kind='official_api', url='https://opencode.ai/inference/go/v1/usage', title='OpenCode Go usage endpoint', accessed_at=fetched_at)
        if not (auth.api_key or auth.bearer_token or auth.headers):
            return AccountSnapshot(provider=self.provider, fetched_at=fetched_at, sources=[src], warnings=['auth_required'], unknown_reasons=['auth_required'])
        try:
            data = _get_json('https://opencode.ai/inference/go/v1/usage', auth)
            windows = []
            allowances = []
            warnings = []
            if isinstance(data, dict):
                # Best-effort mapping; keep unknown on unrecognized shape.
                for k, name, period, reset in [('five_hour', '5 hour', 'rolling_5h', 'rolling'), ('weekly', 'weekly', 'rolling_weekly', 'rolling'), ('monthly', 'monthly', 'billing_month', 'billing_period')]:
                    node = data.get(k) or data.get(period) or {}
                    if isinstance(node, dict):
                        pct = node.get('percent_used')
                        rem = node.get('remaining')
                        used = node.get('used')
                        lim = node.get('limit')
                        windows.append(UsageWindow(
                            id=f'go-{k}', name=name, status='unknown',
                            used=Quantity(float(used), 'unknown') if isinstance(used, (int, float)) else None,
                            remaining=Quantity(float(rem), 'unknown') if isinstance(rem, (int, float)) else None,
                            limit=Quantity(float(lim), 'unknown') if isinstance(lim, (int, float)) else None,
                            percent_used=float(pct) if isinstance(pct, (int, float)) else None,
                            period=period, reset_rule=reset, source=src,
                            unknown_reason=None if isinstance(pct, (int, float)) else 'usage_shape_unrecognized',
                        ))
                if not windows:
                    warnings.append('usage_shape_unrecognized')
            else:
                warnings.append('usage_shape_unrecognized')
            return AccountSnapshot(provider=self.provider, fetched_at=fetched_at, windows=windows, allowances=allowances, sources=[src], warnings=warnings, unknown_reasons=[] if windows else ['usage_shape_unrecognized'])
        except Exception as e:
            return AccountSnapshot(provider=self.provider, fetched_at=fetched_at, sources=[src], warnings=[f'account_fetch_failed:{type(e).__name__}'], unknown_reasons=['account_fetch_failed'])
