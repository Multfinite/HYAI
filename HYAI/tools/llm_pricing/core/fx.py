"""Optional USD normalization. Additive only - never replaces native amount/currency."""

from __future__ import annotations

from dataclasses import replace

from .schema import Money, ModelEstimate, ProviderSnapshot, SourceRef, utc_now_iso


class FxRateProvider:
    """Interface for FX rate providers. Implementations may call external APIs only when explicitly enabled."""

    source_name: str = "unknown"

    def get_rate(self, from_currency: str, to_currency: str = "USD") -> tuple[float | None, str | None]:
        raise NotImplementedError


class StaticFxRateProvider(FxRateProvider):
    def __init__(self, rates: dict[tuple[str, str], float], source_name: str = "static"):
        self.rates = { (k[0].upper(), k[1].upper()): v for k, v in rates.items() }
        self.source_name = source_name

    def get_rate(self, from_currency: str, to_currency: str = "USD") -> tuple[float | None, str | None]:
        key = (from_currency.upper(), to_currency.upper())
        if key in self.rates:
            return self.rates[key], None
        if key[0] == key[1]:
            return 1.0, None
        return None, f"fx_rate_missing:{key[0]}->{key[1]}"


def normalize_money_usd(m: Money | None, fx: FxRateProvider | None) -> Money | None:
    if m is None:
        return None
    if fx is None:
        return m
    if m.amount is None or m.currency is None:
        return replace(m, unknown_reason=m.unknown_reason or "usd_normalization_missing_amount_or_currency")
    if m.currency.upper() == "USD":
        return replace(m, usd_normalized=m.amount, fx_rate=1.0, fx_source=fx.source_name, fx_at=utc_now_iso())
    rate, err = fx.get_rate(m.currency, "USD")
    if rate is None:
        return replace(m, unknown_reason=m.unknown_reason or err)
    return replace(m, usd_normalized=m.amount * rate, fx_rate=rate, fx_source=fx.source_name, fx_at=utc_now_iso())


def normalize_snapshot_usd(snapshot: ProviderSnapshot, fx: FxRateProvider | None) -> ProviderSnapshot:
    if fx is None:
        return snapshot
    # normalize plan prices and model prices in-place copies
    plans = []
    for p in snapshot.plans:
        plans.append(replace(p, price=normalize_money_usd(p.price, fx)))
    models = []
    for m in snapshot.models:
        models.append(replace(
            m,
            input_price=normalize_money_usd(m.input_price, fx),
            output_price=normalize_money_usd(m.output_price, fx),
            cache_read_price=normalize_money_usd(m.cache_read_price, fx),
            cache_write_price=normalize_money_usd(m.cache_write_price, fx),
            request_price=normalize_money_usd(m.request_price, fx),
            image_price=normalize_money_usd(m.image_price, fx),
            long_context_input_price=normalize_money_usd(m.long_context_input_price, fx),
            long_context_output_price=normalize_money_usd(m.long_context_output_price, fx),
        ))
    account = snapshot.account
    if account and account.balance:
        account = replace(account, balance=normalize_money_usd(account.balance, fx))
    return replace(snapshot, plans=plans, models=models, account=account)


def normalize_estimate_usd(est: ModelEstimate, fx: FxRateProvider | None) -> ModelEstimate:
    if fx is None:
        return est
    return replace(
        est,
        overage_cost=normalize_money_usd(est.overage_cost, fx),
        payg_cost=normalize_money_usd(est.payg_cost, fx),
        effective_cost=normalize_money_usd(est.effective_cost, fx),
    )
