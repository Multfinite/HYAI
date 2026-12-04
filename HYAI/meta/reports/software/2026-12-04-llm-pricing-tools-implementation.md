---
id: report.software.2026-12-04-llm-pricing-tools-implementation
title: "Реализация v1 инструментов извлечения цен/квот LLM-провайдеров"
type: report
report_kind: task
domain: software
profile: software/code
status: review
authority: none
visibility: internal
date: "2026-12-04"
workflow: software/feature
decisions:
  - SW-0001
---

# Реализация v1 инструментов извлечения цен/квот LLM-провайдеров

## Задача

Реализовать v1 по контракту `SW-0001`/`docs/specs/llm-pricing-tools-v1.md`: пакет
`HYAI/tools/llm_pricing/` (Python+CLI), 3 адаптера, нормализованная схема, анализатор,
опциональная USD-нормализация, тесты. Ограничения `[А]`: auth только на вызов, секреты
не сохраняются/не логируются; USD — additive опция; неизвестное — `null/unknown_reason`.

## Что сделано

- `HYAI/tools/llm_pricing/core/schema.py` — dataclass-схема: `SourceRef`, `Money`, `Quantity`,
  `Allowance`, `UsageWindow`, `PlanRule`, `Plan`, `ModelRateCard`, `AccountSnapshot`,
  `ProviderSnapshot`, `UsageProfile`, `ModelEstimate`; `_drop_none` сохраняет значимые `null`.
- `HYAI/tools/llm_pricing/core/normalize.py` — нормализация окон/reset, выбор long-context tier,
  money/quantity helpers.
- `HYAI/tools/llm_pricing/core/fx.py` — `StaticFxRateProvider`, additive USD-нормализация
  `usd_normalized/fx_rate/fx_source/fx_at`; без флага/курса исходные поля не меняются.
- `HYAI/tools/llm_pricing/core/analyzer.py` — `compute_payg_cost`, quota/remaining estimate,
  `determine_fit`, `compute_overage_and_effective`, `estimate_model`; unknown -> `unknown/null`.
- `HYAI/tools/llm_pricing/core/cache.py`, `report.py` — snapshot cache (account не пишется по
  умолчанию) и JSON/Markdown рендер.
- `HYAI/tools/llm_pricing/adapters/base.py` — `AuthContext` (redacted), `ProviderAdapter`.
- `HYAI/tools/llm_pricing/adapters/opencode.py`, `commandcode.py`, `nanogpt.py` — public catalog
  scaffolds с SourceRef/allowance/window facts из подтверждённых публичных источников `[И]`;
  account snapshot без auth возвращает `auth_required`, с auth — scaffold `unknown/live_fetch_not_implemented_in_v1_scaffold`.
- `HYAI/tools/llm_pricing/cli.py`, `__main__.py` — CLI `catalog|estimate`, `--usd-normalize`,
  `--fx-rate`, `--account-snapshot`, `--api-key/--bearer-token`.
- `HYAI/tools/llm_pricing/tests/` — 10 unittest: schema, normalize/fx, analyzer, adapters, CLI.
- `HYAI/tools/llm_pricing/README.md` — обновлён статус/структура/CLI.

## Проверка

| Проверка | Команда | Результат |
|---|---|---|
| Unit/contract tests llm_pricing | `python -m unittest discover -s HYAI/tools/llm_pricing/tests -p "test_*.py"` | `rc=0`, Ran 10 tests, OK |
| CLI catalog smoke | `python -m HYAI.tools.llm_pricing catalog --provider opencode --format json` | `rc=0`, JSON snapshot со sources/warnings |
| CLI estimate smoke | `python -m HYAI.tools.llm_pricing estimate --provider opencode --model missing-model --format markdown` | `rc=0`, unknown + warnings/sources, без fabricated zero |
| Пробелы/окончания изменённых файлов | `python HYAI/tools/whitespace.py <changed files>` | ожидается `rc=0` после финального прогона |
| Отчёт | `python HYAI/tools/check_report.py HYAI/meta/reports/software/2026-12-04-llm-pricing-tools-implementation.md` | ожидается `rc=0` после финального прогона |

Полный `python HYAI/tools/run_checks.py` не запускался: изменения ограничены `HYAI/tools/llm_pricing/**` и software report/index; kernel/manifest/schemas/profiles/skills не менялись (`HYAI-INT-31`).

## Риски / ограничения

- Live HTTP/auth fetch для account snapshots не реализован в v1 scaffold: возвращается явный `unknown_reason`, не догадка.
- Model rate cards/eligibility для части провайдеров не machine-readable в scaffold; нужны fixtures/API mapping.
- FX требует явных курсов (`--fx-rate`) или внешнего провайдера; без него USD поля не заполняются.

## Открытые вопросы

- `Q-SW-0001-1`: Command Code authenticated endpoint для used/remaining `[?]`.
- `Q-SW-0001-2`: NanoGPT Pro machine-readable eligibility/rules `[?]`.
- `Q-SW-0001-3`: источник FX и свежесть курса `[?]`.
- `Q-SW-0001-4`: OpenCode allowance burn без account usage endpoint `[?]`.
