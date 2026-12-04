---
id: decision.software.SW-0001
title: "Инструменты извлечения цен/квот LLM-провайдеров и расчёта стоимости"
type: decision
status: review
authority: contract
visibility: internal
scope: software
affects_domains: [software]
affects:
  - "HYAI/tools/llm_pricing/"
  - "docs/specs/llm-pricing-tools-v1.md"
supersedes: null
---

# SW-0001. Инструменты извлечения цен/квот LLM-провайдеров и расчёта стоимости

## Решение

`[А]` Владелец, 2026-12-04: для `opencode.ai`, `commandcode.ai`, `nano-gpt.com` нужны
инструменты HYAI, извлекающие информацию о моделях, тарифах/подписках, квотах и
стоимости; первичен контур подписки/квот/оверджа, pay-as-you-go — вторичный.
`[А]` Владелец, 2026-12-04: размещение v1 — `HYAI/tools/llm_pricing/` (Python-пакет
+ CLI); режим v1 — `public catalog + optional authenticated account snapshot`; auth
только на вызов, секреты не сохраняются и не логируются. `[А]` Владелец, 2026-12-04:
USD-нормализация — отдельная опция, не заменяет исходные значения.

Контракт v1: 1 провайдер = 1 адаптер, стандартный `ProviderSnapshot/AccountSnapshot`,
общий `SubscriptionAnalyzer`. Спецификация — [`docs/specs/llm-pricing-tools-v1.md`](../../../../docs/specs/llm-pricing-tools-v1.md).

## Почему

`[И]` Три целевых сервиса публикуют подписочные лимиты в разных единицах: OpenCode Go —
процент месячного allowance по окнам 5h/weekly/monthly и per-model monthly limit;
Command Code — USD-кредиты/allowances с rolling окнами и per-model лимитами; NanoGPT Pro —
токены/изображения в неделю и правила included/excluded/balance-billed. `[В]` Единый
калькулятор без нормализованной схемы будет дублировать логику провайдеров и терять
источник/дату/неизвестность. `[И]` `HYAI-RES-01..05`, `HYAI-MOD-01..03`, `HYAI-MOD-11`
уже требуют измерять стоимость, не угадывать, и фиксировать дату/источник.

## Границы

- v1 покрывает только 3 провайдера; новые добавляются новым адаптером без правки калькулятора.
- Аккаунтный snapshot опционален; публичный каталог должен работать без auth.
- Секреты не пишутся в cache/log/report (`HYAI-PERM-N02`); сеть/браузер — только по задаче.
- Неизвестные поля — `null + unknown_reason + source`, не `0` и не догадка (`HYAI-PROV-01`).
- USD-нормализация заполняет доп. поля (`usd_normalized`, `fx_*`) только при явном включении и надёжном курсе.

## Открытые вопросы

- `Q-SW-0001-1`: Command Code authenticated account endpoint для used/remaining по окнам — подтвердить API/формат `[?]`.
- `Q-SW-0001-2`: NanoGPT Pro billing rules (cached counts in full, output free on included) — зафиксировать как machine-readable plan rules `[?]`.
- `Q-SW-0001-3`: источник FX-курса и политика свежести для опциональной USD-нормализации `[?]`.
