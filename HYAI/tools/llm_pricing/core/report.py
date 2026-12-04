"""Report rendering for estimates/snapshots."""

from __future__ import annotations

import json
from typing import Any, Iterable

from .schema import ModelEstimate, ProviderSnapshot


def to_json(data: Any) -> str:
    if hasattr(data, 'to_dict'):
        data = data.to_dict()
    return json.dumps(data, ensure_ascii=False, indent=2)


def estimate_to_markdown(est: ModelEstimate) -> str:
    d = est.to_dict()
    lines = [f"# LLM pricing estimate: {est.provider}/{est.model_id}", ""]
    lines.append(f"- Plan: `{est.plan_id}`" if est.plan_id else "- Plan: `(none)`")
    lines.append(f"- Subscription fit: **{est.subscription_fit}**")
    lines.append(f"- Context window: {est.context_window}")
    lines.append(f"- Thinking levels: {', '.join(est.thinking_levels) if est.thinking_levels else '(none/unknown)'}")
    lines.append("")
    lines.append("## Costs")
    for k in ('payg_cost', 'overage_cost', 'effective_cost'):
        v = d.get(k)
        if not v:
            lines.append(f"- {k}: unknown")
        else:
            amt = v.get('amount')
            cur = v.get('currency')
            unit = v.get('unit')
            extra = []
            if v.get('usd_normalized') is not None:
                extra.append(f"usd_normalized={v.get('usd_normalized')}")
            suffix = f" ({', '.join(extra)})" if extra else ""
            lines.append(f"- {k}: {amt} {cur} {unit}{suffix}")
    lines.append("")
    lines.append("## Quota / Remaining")
    if not d.get('remaining_after'):
        lines.append("- unknown")
    else:
        for r in d['remaining_after']:
            lines.append(
                f"- {r.get('allowance_id')}: status={r.get('status')} remaining_after={r.get('remaining_after')} {r.get('unit')} period={r.get('period')} reset={r.get('reset_rule')} reason={r.get('unknown_reason')}"
            )
    if est.warnings:
        lines.append("")
        lines.append("## Warnings")
        for w in est.warnings:
            lines.append(f"- {w}")
    if est.unknown_reasons:
        lines.append("")
        lines.append("## Unknowns")
        for u in est.unknown_reasons:
            lines.append(f"- {u}")
    lines.append("")
    lines.append("## Sources")
    for s in est.sources:
        sd = s.to_dict()
        lines.append(f"- [{sd.get('kind')}] {sd.get('title') or ''} {sd.get('url') or ''}".rstrip())
    return "\n".join(lines) + "\n"


def snapshot_to_markdown(snapshot: ProviderSnapshot) -> str:
    d = snapshot.to_dict()
    lines = [f"# Provider snapshot: {snapshot.provider}", ""]
    lines.append(f"- Fetched at: {snapshot.fetched_at}")
    lines.append(f"- Plans: {len(snapshot.plans)}")
    lines.append(f"- Models: {len(snapshot.models)}")
    lines.append(f"- Account snapshot: {'yes' if snapshot.account else 'no'}")
    if snapshot.warnings:
        lines.append("- Warnings: " + "; ".join(snapshot.warnings))
    if snapshot.unknown_reasons:
        lines.append("- Unknowns: " + "; ".join(snapshot.unknown_reasons))
    lines.append("")
    lines.append("## Sources")
    for s in snapshot.sources:
        sd = s.to_dict()
        lines.append(f"- [{sd.get('kind')}] {sd.get('title') or ''} {sd.get('url') or ''}".rstrip())
    return "\n".join(lines) + "\n"
