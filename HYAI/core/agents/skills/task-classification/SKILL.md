---
id: agents.skills.task-classification
title: "Классификация задач по уровням"
type: reference
status: draft
authority: convention
visibility: internal
---

# Классификация задач

## Уровни (L0–L4)
См. `meta/models/task-levels.yaml`.

| Уровень | Модель | Ревью | GUARD |
|---|---|---|---|
| L0 | free | нет | нет |
| L1 | free → very_low | нет | нет |
| L2 | very_low → low | нет | нет |
| L3 | low → mid | да | да |
| L4 | mid | да | да |

## Типы (task_types)
См. `meta/models/task-types.yaml`. Каждый тип привязан к уровню.

## Тип → уровень → модель

Источник правил — `meta/models/task-model-map.yaml`; выбор выполняет `resolve_model` в `classify_action.py`.

| task_type | Уровень | Primary | Fallback | Review | GUARD |
|---|---|---|---|---|---|
| inspect | L0 | free | deepseek-v4.1-flash-1214 | нет | нет |
| dry_run | L0 | free | qwen3.8-flash | нет | нет |
| format | L0 | free | deepseek-v4.1-flash-1214 | нет | нет |
| docs_touch | L0 | free | qwen3.8-flash | нет | нет |
| literal_edit | L0 | free | deepseek-v4.1-flash-1214 | нет | нет |
| boilerplate | L1 | free | qwen3.8-flash | нет | нет |
| local_bugfix | L1 | free | deepseek-v4.1-flash-1214 | нет | нет |
| test_add | L1 | free | deepseek-v4.1-flash-1214 | нет | нет |
| small_refactor | L1 | free | qwen3.8-flash | нет | нет |
| feature_impl | L2 | deepseek-v4.1-flash-1214 | glm-5.3 | нет | нет |
| bugfix_multi | L2 | deepseek-v4.1-flash-1214 | kimi-k3.1-pro | нет | нет |
| integration | L2 | deepseek-v4.1-flash-1214 | gpt-6.2-sol | нет | нет |
| config_change | L2 | qwen3.8-flash | glm-5.3 | нет | нет |
| refactor_multi | L3 | kimi-k3.1-pro | claude-opus-5.5 | да | да |
| architectural_change | L3 | kimi-k3.1-pro | gemini-4-carbon | да | да |
| research | L3 | gpt-6.2-sol | gemini-4-carbon | да | да |
| synthesis | L3 | kimi-k3.1-pro | claude-opus-5.5 | да | да |
| migration | L3 | gpt-6.2-sol | claude-opus-5.5 | да | да |
| irreversible | L4 | claude-opus-5.5 | claude-fable-5.1 | да | да |
| policy_change | L4 | claude-opus-5.5 | gemini-4-carbon | да | да |
| cross_scope | L4 | claude-opus-5.5 | claude-fable-5.1 | да | да |
| first_run | L4 | claude-opus-5.5 | claude-fable-5.1 | да | да |
| migration_irreversible | L4 | claude-opus-5.5 | claude-fable-5.1 | да | да |

## Как классифицировать
1. Если контракт задачи содержит `task_type` / `task_level` — использовать их.
2. Иначе — вызвать `classify_action.py --hook` (он вернёт `task_type` + `task_level`).
3. Если классификатор не уверен — считать `task_level = L2` (безопасный дефолт).

## Правила
- Free-модели разрешены **только на L0–L1**.
- L3–L4 → обязательный `principles-reviewer`.
- L4 → обязательный `GUARD`-вопрос о политиках.
- Классификация не отменяет `GUARD`: если политика не задана — сначала спросить.

## Как агент узнаёт уровень
- Плагин opencode на `chat.message` классифицирует входящее сообщение → `metadata.hyai_task_level`.
- `classify_action.py` возвращает `task_level` в вердикте `tool.execute.before`.
- Контракт задачи может явно содержать `task_level`.
