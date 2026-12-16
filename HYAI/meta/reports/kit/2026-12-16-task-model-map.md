---
id: report.kit.2026-12-16-task-model-map
title: "Карта «тип задачи → уровень → модель» и resolve_model"
type: report
report_kind: task
domain: kit
profile: kit/domain-builder
status: review
authority: none
visibility: internal
date: "2026-12-16"
workflow: task
---

# Карта «тип задачи → уровень → модель» и resolve_model

## Задача

Добавить машиночитаемую привязку `task_type` → уровень → `primary`/`fallback`/`preferred_models`
(`task-model-map.yaml`), реализовать алгоритм `resolve_model` в классификаторе, дополнить навык
классификации таблицей, обеспечить `cost_class` у моделей и перевести плагин на `resolve_model`.

## Что сделано

- `HYAI/meta/models/task-model-map.yaml` — создан: 22 типа, `selection_rule`, для каждого — уровень, `primary` (класс или модель), `fallback`, `preferred_models`, `review`, `guard`.
- `HYAI/tools/classify_action.py` — `pick_model` заменён на `resolve_model(task_type, routing, pricing)`: primary → preferred → минимум цены среди прошедших оси уровня → fallback → null; режим `--resolve-model` (принимает и один `task_level`, подбирая тип-представитель уровня).
- `HYAI/core/agents/skills/task-classification/SKILL.md` — добавлена таблица «тип → уровень → primary/fallback/review/GUARD».
- `HYAI/meta/reference/llm-pricing.yaml` — выполнен реальный `sync_model_data.py`: цены OpenRouter заполнены для 235 моделей (источник `openrouter:<id>` у каждой записи); добавлены три free-модели из списка владельца (`opencode-free-tier`, `grok-code-fast-free`, `deepseek-v4-flash-free`, 0/0, класс `free`); итого 503 записи, 256 без цены.
- `HYAI/tools/sync_model_data.py` — матчинг OpenRouter предпочитает не-free варианты имени, чтобы бесплатный дубль не давал цену 0.
- `HYAI/tools/check_model_coverage.py` — проверяет согласованность `task-model-map.yaml` (тип есть в `task-types.yaml`, уровень совпадает, модели есть в pricing); модели без `cost_class` выводятся предупреждением (не роняют проверку).
- `HYAI/integrations/opencode/plugins/hyai-review.ts` — `chat.model` вызывает `--resolve-model` с `task_type`/`task_level` из metadata вместо `--pick-model`.
- `HYAI/meta/models/README.md` — перечислен `task-model-map.yaml`.
- Проекции пересобраны: `build_agents.py --write` (26 агентов, 18 навыков).

## Проверка

- `resolve_model` на примерах: `inspect` (L0) → `deepseek-v4.1-flash-1214` через fallback (free-модели не имеют осей); `feature_impl` (L2) → `deepseek-v4.1-flash-1214` (primary); `policy_change` (L4) → `claude-opus-5.5` (primary); `refactor_multi` (L3) → `kimi-k3.1-pro` (primary).
- `python3 HYAI/tools/check_model_coverage.py` → canonical 499; pricing 503; classification 499; проблем 0; предупреждений 256 (без `cost_class`).
- `build_agents --write` → агентов 26; навыков 18.
- `frontmatter --check` → 387 файлов, проблем 0.
- `check_indexes` → 0; `check_links` → 0 битых (1451); `check_rules` → 463/0; `check_report` → 32/0; `whitespace` → 0; `check_domains` → 0; `check_manifest` → 0; `lint_terms` → 0; `assemble_agents --check` → актуален (203 строки).

## Открытые вопросы

- Free-модели не имеют записей в `llm-classification.yaml`, поэтому отсев по осям уровня их не пропускает и `L0` уходит на `fallback` (`very_low`). Варианты: классифицировать free-модели или разрешить неизвестные оси на `L0` — нужно решение.
- 256 моделей остались без `cost_class`: совпадений в OpenRouter нет. Заполнение возможно только вручную или из другого прайс-листа.
- Цены OpenRouter сопоставлены по нормализованному имени; возможны ошибочные пары. Каждая запись хранит `source: openrouter:<id>` и `checked_at`, так что ошибку можно найти и исправить.
- `min_axes` для большинства моделей неизвестны (`null` в классификации) — отсев по осям фактически работает только для 8 моделей снимка.
- Хук `chat.model` в opencode не проверен; `output.model` назначается только для id вида `provider/model`.
