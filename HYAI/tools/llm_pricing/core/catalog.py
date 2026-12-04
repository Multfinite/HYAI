"""Build normalized model catalog across providers.

Output hierarchy (YAML):
models:
  <model_id>:
    providers:
      <provider_domain>:
        pay-as-you-go:
          prices: ...
          quotas: ...
        <plan_id>:
          prices: ...
          quotas: ...
"""

from __future__ import annotations

from typing import Any

from .schema import Allowance, Money, ModelRateCard, Plan, ProviderSnapshot, Quantity

PROVIDER_DOMAINS = {
    "opencode": "opencode.ai",
    "commandcode": "commandcode.ai",
    "nanogpt": "nano-gpt.com",
}


def _money_dict(m: Money | None) -> dict[str, Any] | None:
    if m is None:
        return None
    d = m.to_dict()
    # keep native fields prominent; usd_normalized additive
    return d


def _quantity_dict(q: Quantity | None) -> dict[str, Any] | None:
    if q is None:
        return None
    return q.to_dict()


def _allowance_dict(a: Allowance) -> dict[str, Any]:
    return a.to_dict()


def _plan_quotas(plan: Plan, model_id: str | None = None) -> list[dict[str, Any]]:
    out = []
    for a in plan.allowances:
        if model_id is None or not a.applies_to or model_id in a.applies_to or "all" in a.applies_to:
            out.append(_allowance_dict(a))
    return out


def _model_prices(model: ModelRateCard) -> dict[str, Any]:
    prices: dict[str, Any] = {}
    for k in (
        "input_price", "output_price", "cache_read_price", "cache_write_price",
        "request_price", "image_price", "long_context_input_price", "long_context_output_price",
    ):
        v = getattr(model, k)
        if v is not None:
            prices[k] = _money_dict(v)
    if model.long_context_threshold_tokens is not None:
        prices["long_context_threshold_tokens"] = model.long_context_threshold_tokens
    return prices


def _plan_applies_to_model(plan: Plan, model: ModelRateCard) -> bool | None:
    if model.plan_ids and plan.id in model.plan_ids:
        return True
    if plan.includes_models and model.id in plan.includes_models:
        return True
    if model.plan_ids or plan.includes_models:
        return False
    return None  # unknown


def build_normalized_catalog(snapshots: list[ProviderSnapshot]) -> dict[str, Any]:
    """Build normalized catalog grouped by model, then provider, then plan/payg."""
    models: dict[str, Any] = {}

    # Ensure we have entries for all models seen in snapshots
    for snap in snapshots:
        provider_domain = PROVIDER_DOMAINS.get(snap.provider, snap.provider)
        for model in snap.models:
            entry = models.setdefault(model.id, {
                "name": model.name or model.id,
                "context_window": model.context_window,
                "thinking_levels": list(model.thinking_levels),
                "providers": {},
            })
            # fill missing top-level metadata if first time or previously unknown
            if entry.get("name") in (None, model.id) and model.name:
                entry["name"] = model.name
            if entry.get("context_window") is None and model.context_window is not None:
                entry["context_window"] = model.context_window
            if not entry.get("thinking_levels") and model.thinking_levels:
                entry["thinking_levels"] = list(model.thinking_levels)

            prov = entry["providers"].setdefault(provider_domain, {})

            # pay-as-you-go / list rates
            payg_prices = _model_prices(model)
            prov["pay-as-you-go"] = {
                "prices": payg_prices if payg_prices else None,
                "quotas": None,
                "subscription_effect": model.subscription_effect,
                "source": model.source.to_dict() if model.source else None,
                "unknown_reasons": list(model.unknown_reasons),
            }

            # plan-specific entries
            for plan in snap.plans:
                applies = _plan_applies_to_model(plan, model)
                plan_node: dict[str, Any] = {
                    "applies": applies,  # true/false/null
                    "overage_mode": plan.overage_mode,
                    "prices": payg_prices if payg_prices else None,
                    "quotas": _plan_quotas(plan, model.id) or None,
                    "plan_price": _money_dict(plan.price),
                    "billing_period": plan.billing_period,
                    "source": plan.source.to_dict() if plan.source else None,
                    "unknown_reasons": list(plan.unknown_reasons),
                }
                # remove noisy nulls but keep applies/quotas/prices explicit
                prov[plan.id] = plan_node

    # Also include provider plans even if no models were discovered (scaffold case)
    for snap in snapshots:
        provider_domain = PROVIDER_DOMAINS.get(snap.provider, snap.provider)
        if not snap.models and snap.plans:
            placeholder_id = f"_catalog_{snap.provider}"
            entry = models.setdefault(placeholder_id, {
                "name": f"{provider_domain} catalog (no model rate cards loaded)",
                "context_window": None,
                "thinking_levels": [],
                "providers": {},
            })
            prov = entry["providers"].setdefault(provider_domain, {})
            prov["pay-as-you-go"] = {
                "prices": None,
                "quotas": None,
                "subscription_effect": "unknown",
                "source": None,
                "unknown_reasons": ["model_rate_cards_not_loaded"],
            }
            for plan in snap.plans:
                prov[plan.id] = {
                    "applies": None,
                    "overage_mode": plan.overage_mode,
                    "prices": None,
                    "quotas": _plan_quotas(plan, None) or None,
                    "plan_price": _money_dict(plan.price),
                    "billing_period": plan.billing_period,
                    "source": plan.source.to_dict() if plan.source else None,
                    "unknown_reasons": list(plan.unknown_reasons),
                }

    catalog = {
        "schema": "hyai.llm_pricing.catalog/v1",
        "generated_at": None,
        "generated_date": None,
        "models": models,
        "sources": [],
        "warnings": [],
    }
    # aggregate metadata
    seen_src = set()
    gen_times = []
    for snap in snapshots:
        gen_times.append(snap.fetched_at)
        catalog["warnings"].extend([f"{snap.provider}: {w}" for w in snap.warnings])
        for s in snap.sources:
            key = (s.kind, s.url, s.title)
            if key not in seen_src:
                seen_src.add(key)
                catalog["sources"].append(s.to_dict())
    if gen_times:
        ts = max(gen_times)
        catalog["generated_at"] = ts
        catalog["generated_date"] = ts[:10]
    # dedupe warnings
    catalog["warnings"] = list(dict.fromkeys(catalog["warnings"]))
    return catalog


def catalog_to_yaml(catalog: dict[str, Any]) -> str:
    try:
        import yaml  # type: ignore
    except Exception as e:
        raise RuntimeError("PyYAML is required for YAML export") from e

    class _Dumper(yaml.SafeDumper):
        pass

    def _repr_none(dumper, _):
        return dumper.represent_scalar('tag:yaml.org,2002:null', 'null')

    _Dumper.add_representer(type(None), _repr_none)
    return yaml.dump(catalog, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=120)
