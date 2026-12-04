---
id: decision.kit.KIT-0016
title: "Модельные оси ранжирования: выбор моделей по совокупности осей"
type: decision
status: review
authority: contract
visibility: internal
scope: kit
affects_domains: []
affects:
  - "HYAI/core/kernel/policies/model-selection.md"
  - "HYAI/core/kernel/workflows/team.md"
  - "HYAI/meta/decisions/kit/KIT-0014-model-selection-policy.md"
  - "HYAI/meta/schema/rule-ids.yaml"
supersedes: null
---

# KIT-0016. Модельные оси ранжирования

## Решение

Ранжирование моделей строится по совокупности самостоятельных осей оценки со
своими шкалами, а не по единой тир-лестнице `F/S/M/L` (`HYAI-MOD-05`). Тир остаётся
единицей назначения по доступности, а когнитивные и стоимостные характеристики
выносятся в отдельные оси; ось «cost» — не когнитивная метка тира, а самостоятельная
ось со скидированными ценами (price per 1M tokens, free-quota, статус, потолок,
полосы).

Полный список осей и шкал:

| № | Ось | Единица измерения / шкала | Конкретные значения / возможности |
| --- | --- | --- | --- |
| 1 | Cost | $/запрос; price per 1M tokens (input/output/cache, ступени по контексту); free-quota; статус | F — 0 $/запрос; S/M — дешёвый/стандартный; L — premium; потолок `HYAI-MOD-15`; полосы flash/lite/mini/small vs pro/max/plus/ultra (`HYAI-MOD-16`) |
| 2 | Speed | latency p50/p95 (мс), throughput (tok/s), timeout (с) | p50 < 1 000 … > 5 000; p95 < 2 000 …; throughput ≥ 20 …; timeout per task |
| 3 | Reasoning depth | reasoning tokens / thinking budget | 0 … 8k … 32k … 128k+ |
| 4 | Intellect / executor quality | benchmark score (балл), task success rate (%) | 0–100+; success 70…85…95% |
| 5 | Context length | max input / output tokens | 128k / 200k / 1M; output 4k…64k…128k |
| 6 | Retention | tokens/хронометраж + summarisation/compaction | внутри окна … |
| 7 | Tool-calls | accuracy (%), max calls/task (шт.) | %; шт. |
| 8 | Safety | guardrails pass rate (%) | % |
| 9 | Accuracy / hallucination | accuracy (балл), hallucination rate (%) | балл, % |
| 10 | Determinism | reproducibility (%) | % |
| 11 | Cost-per-success | $ / задача | $/task |
| 12 | Multimodality | capability flags | supported |
| 13 | Memory | retention beyond window | … |
| 14 | SLA | p50/p95/timeout | … |

Исходные оси роли `HYAI-MOD-04`: `реш`, `окно`, `агент`, `модальность`, `срочность`, режим данных.

## Почему

Единая тир-лестница смешивала цену и качество: `F` несла цену, `L` — верх качества,
`S`/`M` — оба смысла одновременно. Оси разделяют эти измерения, а шкалы каждой оси
показывают реальные значения и возможности.

## Последствия

- Ранжирование и подбор моделей идут по осям (14 оси + исходные); конкретные параметры
  моделей вводятся позже по мере данных инвентаря — `HYAI-MOD-01..03`.
- Тир назначения сохраняется (`F` — free/quota, `S/M/L` — полосы) и управляется
  `HYAI-MOD-05`, `HYAI-MOD-15..16`, `HYAI-MOD-18..19`; оси — выбор модели в полосе.

## Связи

Влияет на `HYAI-MOD-05`, `HYAI-MOD-12..20`, `HYAI-DEL-01..10`; заменяет тир-лестницу
как основной инструмент ранжирования качества.
