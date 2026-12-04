"""Subscription-first cost/quota analyzer.

The analyzer is intentionally conservative: unknown data yields `unknown`/null with reasons,
never a fabricated zero.
"""

from __future__ import annotations

from dataclasses import replace
from typing import Any

from .normalize import money_amount, safe_mul, select_token_prices, tokens_to_millions
from .schema import (
    AccountSnapshot,
    Allowance,
    ModelEstimate,
    ModelRateCard,
    Money,
    Plan,
    ProviderSnapshot,
    Quantity,
    SourceRef,
    SubscriptionFit,
    UsageProfile,
)


def _q(value: float | None, unit: str, source: SourceRef | None = None, unknown_reason: str | None = None) -> Quantity:
    return Quantity(value=value, unit=unit, source=source, unknown_reason=unknown_reason)


def _money(amount: float | None, currency: str | None, unit: str, source: SourceRef | None = None, unknown_reason: str | None = None) -> Money | None:
    if amount is None and unknown_reason is None and currency is None:
        return None
    return Money(amount=amount, currency=currency, unit=unit, source=source, unknown_reason=unknown_reason)


def _find_plan(snapshot: ProviderSnapshot, plan_id: str | None) -> Plan | None:
    if plan_id is None:
        return None
    for p in snapshot.plans:
        if p.id == plan_id:
            return p
    return None


def _model_in_plan(model: ModelRateCard, plan: Plan | None) -> bool | None:
    if plan is None:
        return None
    if model.plan_ids and plan.id in model.plan_ids:
        return True
    if plan.includes_models and model.id in plan.includes_models:
        return True
    if model.plan_ids or plan.includes_models:
        return False
    # Fallback: subscription_effect may encode inclusion
    if model.subscription_effect == "included":
        return True
    if model.subscription_effect in {"discounted", "excluded"}:
        return False
    return None


def compute_payg_cost(model: ModelRateCard, usage: UsageProfile) -> tuple[Money | None, list[str]]:
    warnings: list[str] = []
    in_price, out_price, tier_warnings = select_token_prices(model, usage.context_tokens)
    warnings.extend(tier_warnings)
    components: list[float] = []
    currency: str | None = None
    unknown = False

    def add(component: float | None, price: Money | None, label: str) -> None:
        nonlocal currency, unknown
        if component is None or component == 0:
            return
        if price is None or price.amount is None:
            warnings.append(f"{label}_price_unknown")
            unknown = True
            return
        if currency is None:
            currency = price.currency
        elif price.currency != currency:
            warnings.append(f"currency_mismatch:{label}:{price.currency}!={currency}")
            unknown = True
            return
        components.append(component * price.amount)

    add(tokens_to_millions(usage.input_tokens), in_price, "input")
    add(tokens_to_millions(usage.output_tokens), out_price, "output")
    add(tokens_to_millions(usage.cache_read_tokens), model.cache_read_price, "cache_read")
    add(tokens_to_millions(usage.cache_write_tokens), model.cache_write_price, "cache_write")
    add(usage.requests if usage.requests else None, model.request_price, "request")
    add(usage.images if usage.images else None, model.image_price, "image")

    if unknown:
        return _money(None, currency, "payg_total", unknown_reason="payg_price_unknown"), warnings
    if not components:
        # No priced components: could be truly free or unknown. Be conservative.
        has_any_price = any(x is not None for x in [in_price, out_price, model.request_price, model.image_price])
        if has_any_price:
            return Money(amount=0.0, currency=currency or "USD", unit="payg_total"), warnings
        return _money(None, None, "payg_total", unknown_reason="no_payg_price_data"), warnings
    return Money(amount=sum(components), currency=currency or "USD", unit="payg_total"), warnings


def _allowance_applies(a: Allowance, model_id: str) -> bool:
    if not a.applies_to:
        return a.scope in {"plan", "plan_group"}
    return model_id in a.applies_to or "all" in a.applies_to


def _usage_for_metric(metric: str, usage: UsageProfile) -> tuple[float | None, str]:
    if metric == "tokens":
        # conservative total tokens; provider-specific rules may adjust
        return float(usage.input_tokens + usage.output_tokens + usage.cache_read_tokens + usage.cache_write_tokens), "tokens"
    if metric == "input_tokens":
        return float(usage.input_tokens + usage.cache_read_tokens + usage.cache_write_tokens), "input_tokens"
    if metric == "images":
        return float(usage.images), "images"
    if metric == "requests":
        return float(usage.requests), "requests"
    if metric == "percent_allowance":
        return None, "percent_allowance"
    if metric == "credits_usd":
        return None, "credits_usd"
    return None, metric


def estimate_quota(model: ModelRateCard, plan: Plan | None, account: AccountSnapshot | None, usage: UsageProfile) -> tuple[list[Quantity], list[dict[str, Any]], list[str], list[str]]:
    consumed: list[Quantity] = []
    remaining_after: list[dict[str, Any]] = []
    warnings: list[str] = []
    unknowns: list[str] = []

    allowances: list[Allowance] = []
    if account:
        allowances.extend(account.allowances)
    if plan:
        allowances.extend(plan.allowances)
    relevant = [a for a in allowances if _allowance_applies(a, model.id)]
    if not relevant:
        unknowns.append("no_relevant_allowance_data")
        return consumed, remaining_after, warnings, unknowns

    for a in relevant:
        usage_val, unit = _usage_for_metric(a.metric, usage)
        if usage_val is not None and usage_val > 0:
            consumed.append(_q(usage_val, unit, a.source, None))

        limit_v = a.limit.value if a.limit else None
        used_v = a.used.value if a.used else None
        rem_v = a.remaining.value if a.remaining else None
        status = "unknown"
        rem_after: float | None = None
        reason = None

        if a.metric == "percent_allowance":
            # Cannot convert generic request profile to percent without provider rate.
            reason = "percent_allowance_rate_unknown"
            unknowns.append(reason)
        elif rem_v is not None and usage_val is not None:
            rem_after = max(0.0, rem_v - usage_val)
            status = "exhausted" if rem_after <= 0 else "ok"
        elif limit_v is not None and used_v is not None and usage_val is not None:
            rem_after = max(0.0, limit_v - used_v - usage_val)
            status = "exhausted" if rem_after <= 0 else "ok"
        elif limit_v is not None and usage_val is not None and used_v is None and rem_v is None:
            reason = "remaining_unknown_no_usage_snapshot"
            unknowns.append(reason)
        else:
            reason = a.unknown_reason or "remaining_unknown"
            unknowns.append(reason)

        remaining_after.append({
            "allowance_id": a.id,
            "scope": a.scope,
            "metric": a.metric,
            "period": a.period,
            "reset_rule": a.reset_rule,
            "resets_at": a.resets_at,
            "status": status,
            "remaining_before": rem_v,
            "remaining_after": rem_after,
            "unit": a.remaining.unit if a.remaining else (a.limit.unit if a.limit else unit),
            "unknown_reason": reason,
            "source": a.source.to_dict() if a.source else None,
        })
    return consumed, remaining_after, warnings, unknowns


def determine_fit(model: ModelRateCard, plan: Plan | None, payg: Money | None, remaining_after: list[dict[str, Any]], unknowns: list[str]) -> SubscriptionFit:
    in_plan = _model_in_plan(model, plan)
    has_unknown_price = payg is None or payg.amount is None
    has_unknown_remaining = any(r.get("status") == "unknown" for r in remaining_after)
    exhausted = any(r.get("status") == "exhausted" for r in remaining_after)

    if in_plan is False:
        return "not_included"
    if in_plan is None and model.subscription_effect == "unknown":
        return "unknown"
    if has_unknown_remaining or (in_plan is None and unknowns):
        return "unknown"
    if model.subscription_effect == "excluded":
        return "not_included"
    if model.subscription_effect == "discounted" or exhausted:
        return "partial"
    if in_plan is True or model.subscription_effect == "included":
        return "fit"
    return "unknown"


def compute_overage_and_effective(fit: SubscriptionFit, payg: Money | None, plan: Plan | None) -> tuple[Money | None, Money | None, list[str]]:
    warnings: list[str] = []
    if fit == "unknown":
        return _money(None, payg.currency if payg else None, "overage_total", unknown_reason="fit_unknown"), \
               _money(None, payg.currency if payg else None, "effective_total", unknown_reason="fit_unknown"), warnings
    if fit == "fit":
        currency = payg.currency if payg else "USD"
        zero = Money(amount=0.0, currency=currency, unit="total")
        return replace(zero, unit="overage_total"), replace(zero, unit="effective_total"), warnings
    # partial/not_included: conservative - effective equals payg when known
    if payg is None or payg.amount is None:
        reason = payg.unknown_reason if payg else "payg_unknown"
        return _money(None, payg.currency if payg else None, "overage_total", unknown_reason=reason), \
               _money(None, payg.currency if payg else None, "effective_total", unknown_reason=reason), warnings
    overage = Money(amount=payg.amount, currency=payg.currency, unit="overage_total", source=payg.source)
    effective = Money(amount=payg.amount, currency=payg.currency, unit="effective_total", source=payg.source)
    if plan and plan.overage_mode == "block":
        warnings.append("overage_blocked_by_plan")
    return overage, effective, warnings


def estimate_model(snapshot: ProviderSnapshot, model_id: str, usage: UsageProfile, plan_id: str | None = None) -> ModelEstimate:
    model = next((m for m in snapshot.models if m.id == model_id), None)
    plan = _find_plan(snapshot, plan_id)
    if model is None:
        return ModelEstimate(
            provider=snapshot.provider,
            model_id=model_id,
            plan_id=plan_id,
            usage_profile=usage,
            subscription_fit="unknown",
            warnings=[f"model_not_found:{model_id}"],
            unknown_reasons=["model_not_found"],
            sources=list(snapshot.sources),
        )

    warnings: list[str] = []
    unknowns: list[str] = list(model.unknown_reasons)
    payg, payg_warnings = compute_payg_cost(model, usage)
    warnings.extend(payg_warnings)

    consumed, remaining_after, q_warnings, q_unknowns = estimate_quota(model, plan, snapshot.account, usage)
    warnings.extend(q_warnings)
    unknowns.extend(q_unknowns)

    fit = determine_fit(model, plan, payg, remaining_after, unknowns)
    overage, effective, fit_warnings = compute_overage_and_effective(fit, payg, plan)
    warnings.extend(fit_warnings)

    sources = list(snapshot.sources)
    if model.source:
        sources.append(model.source)
    if plan and plan.source:
        sources.append(plan.source)
    # de-duplicate by (kind,url,title)
    seen = set()
    uniq_sources = []
    for s in sources:
        key = (s.kind, s.url, s.title)
        if key in seen:
            continue
        seen.add(key)
        uniq_sources.append(s)

    return ModelEstimate(
        provider=snapshot.provider,
        model_id=model_id,
        plan_id=plan_id,
        usage_profile=usage,
        subscription_fit=fit,
        quota_consumed=consumed,
        remaining_after=remaining_after,
        overage_cost=overage,
        payg_cost=payg,
        effective_cost=effective,
        thinking_levels=list(model.thinking_levels),
        context_window=model.context_window,
        sources=uniq_sources,
        warnings=warnings,
        unknown_reasons=sorted(set(unknowns)),
    )
