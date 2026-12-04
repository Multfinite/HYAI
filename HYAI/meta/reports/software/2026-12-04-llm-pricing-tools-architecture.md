---
id: report.software.2026-12-04-llm-pricing-tools-architecture
title: "Архитектура инструментов извлечения цен/квот LLM-провайдеров"
type: report
report_kind: task
domain: software
profile: software/architect
status: review
authority: none
visibility: internal
date: "2026-12-04"
workflow: software/refactor
decisions:
  - SW-0001
---

# Архитектура инструментов извлечения цен/квот LLM-провайдеров

## Задача

Спроектировать ряд инструментов HYAI для `opencode.ai`, `commandcode.ai`,
`nano-gpt.com`: извлечение данных о моделях, тарифах/подписках, квотах/окнах/лимитах и
стоимости; нормализация в общий контракт; расчёт стоимости и остатка по профилю
использования. Первичный контур — подписка/квоты/оверджа, pay-as-you-go — вторичный.
Ограничения подтверждены владельцем `[А]`: `HYAI/tools/llm_pricing/` (Python+CLI),
`public catalog + optional authenticated account snapshot`, auth только на вызов, без
хранения секретов, USD-нормализация отдельной опцией без замены исходных значений.

## Что сделано

- `docs/specs/llm-pricing-tools-v1.md` — спецификация v1: границы, REQ-LP-001..011,
  архитектура пакета, стандартная схема, маппинг 3 провайдеров, правила расчёта
  `subscription_fit/quota_consumed/remaining_after/overage_cost/payg_cost/effective_cost`,
  безопасность, проверки, открытые вопросы.
- `HYAI/meta/decisions/software/SW-0001-llm-pricing-tools.md` — решение `review` о
  контракте v1, границах, секретах и USD-нормализации.
- `HYAI/meta/decisions/software/README.md` — индекс решений software, добавлен SW-0001.
- `HYAI/meta/decisions/README.md` — добавлен SW-0001 в действующие решения.
- `HYAI/meta/reports/software/README.md` — каталог отчётов software.
- `HYAI/meta/reports/README.md` — добавлен отчёт в индекс.

## Проверка

| Проверка | Команда | Результат |
|---|---|---|
| Пробелы/окончания изменённых файлов | `python HYAI/tools/whitespace.py docs/specs/llm-pricing-tools-v1.md HYAI/meta/decisions/software/SW-0001-llm-pricing-tools.md HYAI/meta/decisions/software/README.md HYAI/meta/decisions/README.md HYAI/meta/reports/software/README.md HYAI/meta/reports/software/2026-12-04-llm-pricing-tools-architecture.md HYAI/meta/reports/README.md HYAI/tools/llm_pricing/README.md` | `rc=0`, проблем: 0 |
| Отчёт | `python HYAI/tools/check_report.py HYAI/meta/reports/software/2026-12-04-llm-pricing-tools-architecture.md` | `rc=0`, отчёты: 1; ошибок: 0 |
| Решения | `python HYAI/tools/check_decisions.py` | `rc=0`, ошибок: 0; предупреждений: 0 |

Полный `python HYAI/tools/run_checks.py` не запускался: изменения ограничены spec/decision/report/index и новым каркасом пакета `HYAI/tools/llm_pricing/`; манифест, схемы, профили, навыки, kernel policy не менялись (`HYAI-INT-31`).

## Открытые вопросы

- `Q-SW-0001-1`: Command Code authenticated endpoint для used/remaining по окнам — подтвердить `[?]`.
- `Q-SW-0001-2`: NanoGPT Pro machine-readable eligibility/rules для included models — подтвердить `[?]`.
- `Q-SW-0001-3`: источник FX и свежесть курса для опциональной USD-нормализации `[?]`.
- `Q-SW-0001-4`: OpenCode allowance burn без account usage endpoint — оценка/ограничение `[?]`.
