"""CLI for HYAI llm_pricing tools.

Examples:
  python HYAI/tools/llm_pricing/cli.py catalog --provider opencode
  python HYAI/tools/llm_pricing/cli.py estimate --provider nanogpt --model foo --input-tokens 1000 --output-tokens 200
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if __name__ == "__main__" and __package__ is None:
    # Allow direct execution: python HYAI/tools/llm_pricing/cli.py ...
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from HYAI.tools.llm_pricing.adapters.base import AuthContext
from HYAI.tools.llm_pricing.adapters.commandcode import CommandCodeAdapter
from HYAI.tools.llm_pricing.adapters.nanogpt import NanoGPTAdapter
from HYAI.tools.llm_pricing.adapters.opencode import OpenCodeAdapter
from HYAI.tools.llm_pricing.core.analyzer import estimate_model
from HYAI.tools.llm_pricing.core.catalog import build_normalized_catalog, catalog_to_yaml
from HYAI.tools.llm_pricing.core.fx import StaticFxRateProvider, normalize_estimate_usd, normalize_snapshot_usd
from HYAI.tools.llm_pricing.core.opencode_auth import resolve_from_opencode_auth
from HYAI.tools.llm_pricing.core.report import estimate_to_markdown, snapshot_to_markdown, to_json
from HYAI.tools.llm_pricing.core.schema import UsageProfile

ADAPTERS = {
    'opencode': OpenCodeAdapter,
    'commandcode': CommandCodeAdapter,
    'nanogpt': NanoGPTAdapter,
}


def _adapter(name: str):
    cls = ADAPTERS.get(name)
    if not cls:
        raise SystemExit(f'unknown provider: {name}')
    return cls()


def _fx(args: argparse.Namespace):
    if not args.usd_normalize:
        return None
    if args.fx_rate:
        # format: CUR=RATE,CUR=RATE
        rates = {}
        for part in args.fx_rate.split(','):
            part = part.strip()
            if not part:
                continue
            cur, rate = part.split('=', 1)
            rates[(cur.strip().upper(), 'USD')] = float(rate)
        return StaticFxRateProvider(rates, source_name=args.fx_source or 'cli-static')
    # USD normalization requested but no rates supplied: return provider that marks unknown.
    return StaticFxRateProvider({}, source_name=args.fx_source or 'missing-fx-rates')


def _resolve_auth(args: argparse.Namespace, provider: str) -> AuthContext:
    if args.api_key or args.bearer_token:
        return AuthContext(api_key=args.api_key, bearer_token=args.bearer_token)
    if getattr(args, 'from_opencode_auth', False):
        auth = resolve_from_opencode_auth(provider)
        if auth is not None:
            return auth
    if getattr(args, 'prompt_auth', False):
        import getpass
        key = getpass.getpass(f'{provider} API key/token (input hidden, not stored): ')
        if key:
            return AuthContext(api_key=key)
    return AuthContext()


def _collect_snapshots(args: argparse.Namespace):
    providers = args.provider if isinstance(args.provider, list) else [args.provider]
    snapshots = []
    for provider in providers:
        adapter = _adapter(provider)
        snap = adapter.fetch_public_catalog()
        if args.account_snapshot:
            auth = _resolve_auth(args, provider)
            snap.account = adapter.fetch_account_snapshot(auth)
        snap = normalize_snapshot_usd(snap, _fx(args))
        snapshots.append(snap)
    return snapshots


def cmd_catalog(args: argparse.Namespace) -> int:
    snapshots = _collect_snapshots(args)
    if args.format == 'yaml':
        catalog = build_normalized_catalog(snapshots)
        out = catalog_to_yaml(catalog)
    elif args.format == 'markdown':
        out = '\n\n'.join(snapshot_to_markdown(s) for s in snapshots)
    else:
        out = to_json(snapshots[0] if len(snapshots) == 1 else [s.to_dict() for s in snapshots])
    output = args.output
    if args.format == 'yaml' and not output and not getattr(args, 'stdout', False):
        output = str(Path(__file__).resolve().parent / 'catalog.v1.full.yaml')
    if output:
        Path(output).write_text(out, encoding='utf-8')
        if not getattr(args, 'quiet', False):
            print(output)
    else:
        print(out)
    return 0


def cmd_estimate(args: argparse.Namespace) -> int:
    adapter = _adapter(args.provider)
    snap = adapter.fetch_public_catalog()
    if args.account_snapshot:
        auth = _resolve_auth(args, args.provider)
        snap.account = adapter.fetch_account_snapshot(auth)
    usage = UsageProfile(
        input_tokens=args.input_tokens,
        output_tokens=args.output_tokens,
        cache_read_tokens=args.cache_read_tokens,
        cache_write_tokens=args.cache_write_tokens,
        requests=args.requests,
        images=args.images,
        thinking_level=args.thinking_level,
        context_tokens=args.context_tokens,
    )
    est = estimate_model(snap, args.model, usage, plan_id=args.plan)
    est = normalize_estimate_usd(est, _fx(args))
    out = estimate_to_markdown(est) if args.format == 'markdown' else to_json(est)
    print(out)
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog='llm-pricing', description='HYAI LLM pricing/quota extraction and cost analysis')
    sub = p.add_subparsers(dest='cmd', required=True)

    def common(sp: argparse.ArgumentParser, allow_multi_provider: bool = False) -> None:
        if allow_multi_provider:
            sp.add_argument('--provider', nargs='+', required=True, choices=sorted(ADAPTERS))
        else:
            sp.add_argument('--provider', required=True, choices=sorted(ADAPTERS))
        formats = ['json', 'markdown', 'yaml'] if allow_multi_provider else ['json', 'markdown']
        sp.add_argument('--format', choices=formats, default='json')
        sp.add_argument('--output', help='Write output to file; YAML catalog defaults to HYAI/tools/llm_pricing/catalog.v1.full.yaml')
        sp.add_argument('--stdout', action='store_true', help='Print to stdout even when YAML default output path applies')
        sp.add_argument('--quiet', action='store_true', help='Do not print output path')
        sp.add_argument('--account-snapshot', action='store_true')
        sp.add_argument('--api-key')
        sp.add_argument('--bearer-token')
        sp.add_argument('--from-opencode-auth', action='store_true', help='Resolve credentials from `opencode auth export` in memory; never logs/persists secrets')
        sp.add_argument('--prompt-auth', action='store_true', help='Prompt hidden credential per provider; never logs/persists secrets')
        sp.add_argument('--usd-normalize', action='store_true')
        sp.add_argument('--fx-rate', help='Comma-separated CUR=RATE to USD, e.g. EUR=1.08')
        sp.add_argument('--fx-source')

    sp = sub.add_parser('catalog', help='Fetch provider catalog snapshot(s); YAML outputs normalized model->providers->plans')
    common(sp, allow_multi_provider=True)
    sp.set_defaults(func=cmd_catalog)

    sp = sub.add_parser('estimate', help='Estimate model cost/quota for usage profile')
    common(sp)
    sp.add_argument('--model', required=True)
    sp.add_argument('--plan')
    sp.add_argument('--input-tokens', type=float, default=0)
    sp.add_argument('--output-tokens', type=float, default=0)
    sp.add_argument('--cache-read-tokens', type=float, default=0)
    sp.add_argument('--cache-write-tokens', type=float, default=0)
    sp.add_argument('--requests', type=float, default=1)
    sp.add_argument('--images', type=float, default=0)
    sp.add_argument('--thinking-level')
    sp.add_argument('--context-tokens', type=float)
    sp.set_defaults(func=cmd_estimate)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == '__main__':
    raise SystemExit(main())
