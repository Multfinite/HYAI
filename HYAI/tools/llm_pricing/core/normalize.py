"""Normalization helpers for units, windows, reset rules, and tier selection."""

from __future__ import annotations

from dataclasses import replace
from typing import Any

from .schema import Money, ModelRateCard, Quantity, SourceRef


WINDOW_ALIASES = {
    "5h": "rolling_5h",
    "five_hour": "rolling_5h",
    "rolling_5h": "rolling_5h",
    "weekly": "rolling_weekly",
    "rolling_weekly": "rolling_weekly",
    "calendar_month": "calendar_month",
    "monthly": "billing_month",
    "billing_month": "billing_month",
    "daily": "daily",
}

RESET_ALIASES = {
    "rolling": "rolling",
    "calendar": "calendar",
    "billing": "billing_period",
    "billing_period": "billing_period",
}


def normalize_window_period(value: str | None) -> str | None:
    if not value:
        return value
    return WINDOW_ALIASES.get(value.lower().strip(), value.lower().strip())


def normalize_reset_rule(value: str | None) -> str | None:
    if not value:
        return value
    return RESET_ALIASES.get(value.lower().strip(), value.lower().strip())


def quantity(value: float | int | None, unit: str, source: SourceRef | None = None, unknown_reason: str | None = None) -> Quantity:
    return Quantity(value=float(value) if value is not None else None, unit=unit, source=source, unknown_reason=unknown_reason)


def money(amount: float | int | None, currency: str | None, unit: str, period: str | None = None,
          source: SourceRef | None = None, unknown_reason: str | None = None) -> Money:
    return Money(amount=float(amount) if amount is not None else None, currency=currency, unit=unit,
                 period=period, source=source, unknown_reason=unknown_reason)


def tokens_to_millions(tokens: float | int | None) -> float | None:
    if tokens is None:
        return None
    return float(tokens) / 1_000_000.0


def select_token_prices(model: ModelRateCard, context_tokens: float | None) -> tuple[Money | None, Money | None, list[str]]:
    """Select input/output token prices, applying long-context tier when threshold is known and exceeded."""
    warnings: list[str] = []
    in_price = model.input_price
    out_price = model.output_price
    threshold = model.long_context_threshold_tokens
    if context_tokens is not None and threshold is not None and context_tokens > threshold:
        if model.long_context_input_price is not None:
            in_price = model.long_context_input_price
        else:
            warnings.append(f"long_context_input_price_unknown threshold={threshold}")
        if model.long_context_output_price is not None:
            out_price = model.long_context_output_price
        else:
            warnings.append(f"long_context_output_price_unknown threshold={threshold}")
    elif context_tokens is not None and threshold is None and (model.long_context_input_price or model.long_context_output_price):
        warnings.append("long_context_threshold_unknown")
    return in_price, out_price, warnings


def money_amount(m: Money | None) -> float | None:
    if m is None:
        return None
    return m.amount


def safe_mul(a: float | None, b: float | None) -> float | None:
    if a is None or b is None:
        return None
    return a * b


def clone_money(m: Money | None, **changes: Any) -> Money | None:
    if m is None:
        return None
    return replace(m, **changes)
