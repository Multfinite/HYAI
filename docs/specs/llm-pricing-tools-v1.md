---
id: docs.spec.llm-pricing-tools-v1
title: "Спецификация: инструменты цен/квот LLM-провайдеров v1"
type: spec
status: review
authority: normative
visibility: internal
version: "0.1"
updated: "2026-12-04"
domain: software
profile: architect
decision: SW-0001
---

# Спецификация: инструменты цен/квот LLM-провайдеров v1

## 1. Цель

`[А]` Определить контракт v1 для инструментов HYAI, которые извлекают данные о моделях,
тарифах/подписках, квотах/окнах/лимитах и стоимости у `opencode.ai`, `commandcode.ai`,
`nano-gpt.com`, нормализуют их в общий формат и считают оценку стоимости/остатка по
`UsageProfile`. Первичный контур — подписка и квоты; pay-as-you-go — вторичный.

## 2. Границы

| Входит в v1 | Не входит в v1 |
|---|---|
| 3 адаптера: `opencode`, `commandcode`, `nanogpt` | Другие провайдеры |
| Public catalog + optional authenticated account snapshot | Хранение секретов, фоновые агенты сбора |
| Нормализованная схема, анализатор, CLI, JSON/Markdown отчёт | UI, биллинг, автопокупка кредитов |
| Опциональная USD-нормализация как доп. поля | Замена исходных валют/единиц на USD |
| Контрактные тесты на fixtures/snapshots | Полная интеграция со всеми auth-потоками |

## 3. Требования

| ID | Требование | Проверка |
|---|---|---|
| `REQ-LP-001` | Один провайдер реализуется одним адаптером с общим интерфейсом. | Contract test: адаптер возвращает `ProviderSnapshot`/`AccountSnapshot`. |
| `REQ-LP-002` | Public catalog собирается без auth. | Интеграционный/fixture test без секретов. |
| `REQ-LP-003` | Account snapshot опционален, auth передаётся только на вызов; секреты не пишутся в cache/log/report. | Code review + тест маскирования/отсутствия секретов. |
| `REQ-LP-004` | Исходные значения сохраняются: `amount,currency,unit,period,reset_rule,source,fetched_at`. | Schema validation: поля присутствуют. |
| `REQ-LP-005` | USD-нормализация выключена по умолчанию; при включении заполняет только `usd_normalized,fx_rate,fx_source,fx_at`. | Unit test: без флага USD-поля null; исходные поля неизменны. |
| `REQ-LP-006` | Неизвестное значение кодируется как `null + unknown_reason + warning/source`, не `0`. | Unit tests на missing fields. |
| `REQ-LP-007` | Отчёт по модели содержит: `subscription_fit`, `quota_consumed`, `remaining_after`, `overage_cost`, `payg_cost`, `effective_cost`, `thinking_levels`, `context_window`, `sources`. | Schema/output test. |
| `REQ-LP-008` | Калькулятор различает rolling/calendar/billing-period reset и shared-pool/per-model allowances. | Unit tests на окна и reset rules. |
| `REQ-LP-009` | NanoGPT Pro rules учитываются отдельно: cached input counts in full; output free on included open-source models; excluded features billed from balance. | Fixture test NanoGPT Pro. |
| `REQ-LP-010` | Command Code overage: on-demand/top-up not throttled; при превышении окна on-demand тратится первым, сохраняя monthly allocation. | Fixture test Command Code. |
| `REQ-LP-011` | OpenCode Go: 5h/weekly/monthly окна и per-model monthly limit/common allowance отражаются в отчёте. | Fixture test OpenCode Go. |

## 4. Архитектура

```text
HYAI/tools/llm_pricing/
  adapters/
    base.py           # ProviderAdapter protocol
    opencode.py
    commandcode.py
    nanogpt.py
  core/
    schema.py         # dataclasses/pydantic models
    normalize.py      # units, tiers, windows, reset rules
    fx.py             # optional USD normalization
    analyzer.py       # subscription_fit/quota/overage/payg/effective
    cache.py          # snapshot cache with fetched_at/source/ttl
    report.py         # JSON + Markdown
  cli.py
  tests/
    fixtures/
    test_schema.py
    test_normalize.py
    test_analyzer.py
    test_adapters_*.py
```

## 5. Стандартная схема

Схема v1 (draft 2020-12) фиксирует сущности: `SourceRef`, `Money`, `Quantity`, `Allowance`,
`UsageWindow`, `Plan`, `AccountSnapshot`, `ModelRateCard`/token price, `ModelEstimate`.
Полный JSON Schema — в приложении A этого документа (черновик, для реализации и contract tests).

Ключевые правила:

- `Money.amount/currency/unit` — исходные; `usd_normalized/fx_*` — только опциональные доп. поля.
- `Quantity.value=null` допустим при `unknown_reason`.
- `Allowance` различает `scope`, `metric`, `period`, `reset_rule`, `shared_pool`.
- `UsageWindow` различает `status`, `used`, `remaining`, `limit`, `percent_used`, `resets_at`.
- `ModelEstimate` всегда содержит `sources`, `warnings`, `unknowns` не прячет.

## 6. Маппинг провайдеров

| Провайдер | Источник `[И]` | Нормализованные поля | Unknown/gap `[?]` |
|---|---|---|---|
| OpenCode | Go docs/console: Go/Go Plus/Go Teams, 5h 20%, weekly 50%, monthly billing period, общий allowance + per-model monthly limit | `Plan`, `Allowance`, `UsageWindow`, `ModelRateCard.subscription_effect` | Точный burn по запросу без usage API — `rate_unknown` |
| OpenCode | `/inference/go/v1/usage` | `AccountSnapshot.windows` | Требует валидный Go-covered key — `auth_required` |
| OpenCode | Extra Usage/payg balance, Go Teams starts on | `overage.mode=extra_usage_balance`, `extra_usage_enabled` | Balance/charges — `auth_required` |
| Command Code | Pricing/Go/GOAT/Pro pages: plan prices, rolling windows, per-model allowances, on-demand first | `Plan`, `Allowance`, `UsageWindow`, `overage.mode=on_demand_credits` | Auth endpoint для used/remaining — `endpoint_unverified` |
| Command Code | Max premium/standard pools | `Allowance.scope=plan_group` | Membership моделей в group — `group_membership_unknown` |
| NanoGPT | Pricing: Pro $12, 60M input/week, 100 images/day, reset Mon 00:00 UTC, included/excluded rules | `Plan`, `Allowance`, `model_access`, overage `payg_balance` | Точный reset images/eligibility flags — `eligibility_unknown` |
| NanoGPT | `/api/v1/models?detailed=true`, subscription/paid models | `ModelRateCard` payg/context/tiers/capabilities | Route-dependent prices — фиксировать source/selected route |
| NanoGPT | `/api/check-balance`, usage/request billing | `AccountSnapshot.balance`, optional request cost | Auth required; billing lookup 24h window |

## 7. Правила расчёта

### 7.1 `subscription_fit`

`fit` — модель/фича включена, профиль покрывается плановыми правилами, критичных unknown нет.
`partial` — доступ есть, но часть профиля вне плана: overage, discount-only, excluded feature,
лимит/окно исчерпан, subset метрик.
`not_included` — модель/фича не в плане или требует другого плана/баланса как основного пути.
`unknown` — нет данных для надёжного решения; не повышать до `fit`.

### 7.2 `quota_consumed`

Считать нативные метрики. NanoGPT Pro: cached input counts in full; output free on included
models. OpenCode: percent-allowance/model monthly limit по rate card или usage report.
Command Code: credits_usd per model allowance из общего пула. Shared pool отражать через
`consumes_from`.

### 7.3 `remaining_after`

`remaining = max(0, remaining-known - consumed)`, либо из `limit-used-consumed`,
либо из `percent`. Нет данных — `null + remaining_unknown`. Статус: `ok/exhausted/rate_limited/unknown`.

### 7.4 `overage_cost`

Покрытая часть = 0. Непокрытая часть считается по правилу плана: `extra_usage_balance`/`payg_balance`
→ payg/list rate; `on_demand_credits` → model cost/top-up; `block` → warning, не денежный 0 как успех.
Неизвестная цена — `null + overage_price_unknown`.

### 7.5 `payg_cost`

Тот же профиль по payg/list rate модели без учёта подписочной включённости. Учитывать
long-context tiers, cache read/write, request/image pricing. Tier/rate unknown — `null + reason`.

### 7.6 `effective_cost`

`fit` → 0 денежного overage + consumed quota. `partial` → overage. `not_included` → payg/balance-billed.
`unknown` → `null`. Нативные значения обязательны; `usd_normalized` только при опции и валидном FX.

## 8. Безопасность и доступ

- `HYAI-PERM-N02`: секреты не читать в отчёт, не писать в cache/log.
- `HYAI-PERM-A04`: сетевые вызовы только к разрешённым endpoint провайдеров.
- Auth: явный аргумент вызова; no token persistence by default.
- Cache: хранить только нормализованные snapshots и публичные/аккаунтные данные, разрешённые политикой; по умолчанию account snapshots не кэшировать на диск без явного флага.

## 9. Проверки

| Уровень | Что проверяет |
|---|---|
| Schema tests | JSON Schema / dataclass validation, required fields, unknown handling |
| Normalize tests | Единицы, окна, reset rules, long-context tiers, USD optionality |
| Analyzer tests | `fit/partial/not_included/unknown`, quota consumed, remaining, overage, payg, effective |
| Adapter fixture tests | Фикстуры ответов/страниц 3 провайдеров, mapping, provenance |
| CLI smoke tests | JSON/Markdown output, no secrets in output, `--usd-normalize` opt-in |

## 10. Открытые вопросы

| Q-ID | Вопрос | Влияние |
|---|---|---|
| `Q-SW-0001-1` | Command Code: есть ли стабильный auth endpoint для текущего used/remaining по окнам? | AccountSnapshot полнота |
| `Q-SW-0001-2` | NanoGPT: machine-readable eligibility/rules для Pro included models? | `subscription_fit` точность |
| `Q-SW-0001-3` | Источник FX и политика свежести для USD-нормализации? | `fx.py` контракт |
| `Q-SW-0001-4` | OpenCode: надёжный расчёт allowance burn без account usage endpoint? | Оценка до auth |

## Приложение A. JSON Schema (draft)

Полевая схема вынесена в `HYAI/tools/llm_pricing/core/schema.py` при реализации; в v1 spec
каноничен JSON Schema draft 2020-12, согласованный с разделом 5 (в ответе архитектора и в
будущем файле `docs/specs/llm-pricing-tools-v1.schema.json` при необходимости).
