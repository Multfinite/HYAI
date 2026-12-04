"""Normalized schema for LLM pricing/quota snapshots.

Unknown values are represented as ``None`` plus ``unknown_reason``/warnings, never as 0.
USD normalization fields are optional additive fields and must not replace native values.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Literal

SCHEMA_VERSION = "llm-pricing-v1"
SCHEMA_DRAFT = "https://json-schema.org/draft/2020-12/schema"

ProviderName = Literal["opencode", "commandcode", "nanogpt"]
SnapshotKind = Literal["provider_catalog", "account_snapshot"]
SubscriptionFit = Literal["fit", "partial", "not_included", "unknown"]
WindowStatus = Literal["ok", "exhausted", "rate_limited", "unknown"]
OverageMode = Literal[
    "extra_usage_balance",
    "on_demand_credits",
    "payg_balance",
    "block",
    "none",
    "unknown",
]


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


_KEEP_NONE_KEYS = {"value", "amount", "currency", "used", "remaining", "limit", "percent_used", "context_window", "resets_at"}


def _drop_none(value: Any, keep_none_keys: set[str] | None = None) -> Any:
    keep = _KEEP_NONE_KEYS if keep_none_keys is None else keep_none_keys
    if isinstance(value, dict):
        out = {}
        for k, v in value.items():
            if v is None and k not in keep:
                continue
            out[k] = _drop_none(v, keep)
        return out
    if isinstance(value, list):
        return [_drop_none(v, keep) for v in value]
    return value


@dataclass
class SourceRef:
    kind: str  # official_docs|official_api|official_console|official_page|fixture|other
    url: str | None = None
    title: str | None = None
    accessed_at: str | None = None
    note: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return _drop_none(asdict(self))


@dataclass
class Money:
    amount: float | None
    currency: str | None
    unit: str  # e.g. usd_per_million_input_tokens, usd_per_request, usd_per_month
    period: str | None = None
    source: SourceRef | None = None
    unknown_reason: str | None = None
    usd_normalized: float | None = None
    fx_rate: float | None = None
    fx_source: str | None = None
    fx_at: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        if self.source is not None:
            data["source"] = self.source.to_dict()
        return _drop_none(data)


@dataclass
class Quantity:
    value: float | None
    unit: str
    source: SourceRef | None = None
    unknown_reason: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        if self.source is not None:
            data["source"] = self.source.to_dict()
        return _drop_none(data)


@dataclass
class Allowance:
    id: str
    scope: str  # plan|plan_group|model|feature
    metric: str  # percent_allowance|tokens|credits_usd|images|requests|unknown
    limit: Quantity | None = None
    used: Quantity | None = None
    remaining: Quantity | None = None
    period: str | None = None  # rolling_5h|rolling_weekly|calendar_month|billing_month|weekly|daily|unknown
    reset_rule: str | None = None
    resets_at: str | None = None
    shared_pool: bool | None = None
    consumes_from: list[str] = field(default_factory=list)
    applies_to: list[str] = field(default_factory=list)  # model ids or feature ids
    source: SourceRef | None = None
    unknown_reason: str | None = None
    notes: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        if self.source is not None:
            data["source"] = self.source.to_dict()
        data["limit"] = self.limit.to_dict() if self.limit else None
        data["used"] = self.used.to_dict() if self.used else None
        data["remaining"] = self.remaining.to_dict() if self.remaining else None
        return _drop_none(data)


@dataclass
class UsageWindow:
    id: str
    name: str
    status: WindowStatus = "unknown"
    used: Quantity | None = None
    remaining: Quantity | None = None
    limit: Quantity | None = None
    percent_used: float | None = None
    period: str | None = None
    reset_rule: str | None = None
    resets_at: str | None = None
    source: SourceRef | None = None
    unknown_reason: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        if self.source is not None:
            data["source"] = self.source.to_dict()
        for k in ("used", "remaining", "limit"):
            v = getattr(self, k)
            data[k] = v.to_dict() if v else None
        return _drop_none(data)


@dataclass
class PlanRule:
    id: str
    kind: str
    value: Any = None
    applies_to: list[str] = field(default_factory=list)
    source: SourceRef | None = None
    unknown_reason: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        if self.source is not None:
            data["source"] = self.source.to_dict()
        return _drop_none(data)


@dataclass
class Plan:
    id: str
    name: str
    provider: ProviderName
    price: Money | None = None
    billing_period: str | None = None
    allowances: list[Allowance] = field(default_factory=list)
    rules: list[PlanRule] = field(default_factory=list)
    overage_mode: OverageMode = "unknown"
    includes_models: list[str] = field(default_factory=list)
    excludes_features: list[str] = field(default_factory=list)
    source: SourceRef | None = None
    notes: list[str] = field(default_factory=list)
    unknown_reasons: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        if self.source is not None:
            data["source"] = self.source.to_dict()
        if self.price is not None:
            data["price"] = self.price.to_dict()
        data["allowances"] = [a.to_dict() for a in self.allowances]
        data["rules"] = [r.to_dict() for r in self.rules]
        return _drop_none(data)


@dataclass
class ModelRateCard:
    id: str
    provider: ProviderName
    name: str | None = None
    context_window: int | None = None
    input_modalities: list[str] = field(default_factory=list)
    output_modalities: list[str] = field(default_factory=list)
    thinking_levels: list[str] = field(default_factory=list)
    input_price: Money | None = None
    output_price: Money | None = None
    cache_read_price: Money | None = None
    cache_write_price: Money | None = None
    request_price: Money | None = None
    image_price: Money | None = None
    long_context_threshold_tokens: int | None = None
    long_context_input_price: Money | None = None
    long_context_output_price: Money | None = None
    subscription_effect: str | None = None  # included|discounted|excluded|unknown
    plan_ids: list[str] = field(default_factory=list)
    source: SourceRef | None = None
    notes: list[str] = field(default_factory=list)
    unknown_reasons: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        if self.source is not None:
            data["source"] = self.source.to_dict()
        for k in (
            "input_price", "output_price", "cache_read_price", "cache_write_price",
            "request_price", "image_price", "long_context_input_price", "long_context_output_price",
        ):
            v = getattr(self, k)
            data[k] = v.to_dict() if v else None
        return _drop_none(data)


@dataclass
class AccountSnapshot:
    provider: ProviderName
    fetched_at: str
    kind: SnapshotKind = "account_snapshot"
    plan_id: str | None = None
    balance: Money | None = None
    windows: list[UsageWindow] = field(default_factory=list)
    allowances: list[Allowance] = field(default_factory=list)
    sources: list[SourceRef] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    unknown_reasons: list[str] = field(default_factory=list)
    raw_ref: str | None = None  # path/id, never raw secret

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        if self.balance is not None:
            data["balance"] = self.balance.to_dict()
        data["windows"] = [w.to_dict() for w in self.windows]
        data["allowances"] = [a.to_dict() for a in self.allowances]
        data["sources"] = [s.to_dict() for s in self.sources]
        return _drop_none(data)


@dataclass
class ProviderSnapshot:
    provider: ProviderName
    fetched_at: str
    kind: SnapshotKind = "provider_catalog"
    plans: list[Plan] = field(default_factory=list)
    models: list[ModelRateCard] = field(default_factory=list)
    account: AccountSnapshot | None = None
    sources: list[SourceRef] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    unknown_reasons: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["plans"] = [p.to_dict() for p in self.plans]
        data["models"] = [m.to_dict() for m in self.models]
        data["account"] = self.account.to_dict() if self.account else None
        data["sources"] = [s.to_dict() for s in self.sources]
        return _drop_none(data)


@dataclass
class UsageProfile:
    input_tokens: float = 0
    output_tokens: float = 0
    cache_read_tokens: float = 0
    cache_write_tokens: float = 0
    requests: float = 1
    images: float = 0
    thinking_level: str | None = None
    context_tokens: float | None = None

    def to_dict(self) -> dict[str, Any]:
        return _drop_none(asdict(self))


@dataclass
class ModelEstimate:
    provider: ProviderName
    model_id: str
    plan_id: str | None
    usage_profile: UsageProfile
    subscription_fit: SubscriptionFit
    quota_consumed: list[Quantity] = field(default_factory=list)
    remaining_after: list[dict[str, Any]] = field(default_factory=list)
    overage_cost: Money | None = None
    payg_cost: Money | None = None
    effective_cost: Money | None = None
    thinking_levels: list[str] = field(default_factory=list)
    context_window: int | None = None
    sources: list[SourceRef] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    unknown_reasons: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["usage_profile"] = self.usage_profile.to_dict()
        data["quota_consumed"] = [q.to_dict() for q in self.quota_consumed]
        for k in ("overage_cost", "payg_cost", "effective_cost"):
            v = getattr(self, k)
            data[k] = v.to_dict() if v else None
        data["sources"] = [s.to_dict() for s in self.sources]
        return _drop_none(data)
