---
id: report.kit.2026-12-16-orchestrator-mandatory
title: "Обязательный оркестратор для координатора и планировщика"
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

# Обязательный оркестратор для координатора и планировщика

## Задача

Заставить координатора/планировщика использовать `opencode-ensemble` для работ уровня `L2` и выше, если плагин доступен; вне opencode — fallback на аналогичные оркестраторы. Три слоя: детекция → правило роли → перехват в плагине.

## Что сделано

- `HYAI/meta/models/task-model-map.yaml` — добавлена секция `orchestrator_fallback`: `enforce_from_level: L2`, кандидаты (`opencode-ensemble` с `allowed_prefix: team_`, `claude-subagents`, `openai-handoffs`, `langgraph-supervisor`, `crewai-hierarchical`, `autogen-groupchat`, `inline`).
- `HYAI/tools/classify_action.py` — добавлены `detect_orchestrator(tool_names)` (детекция по инструментам среды из YAML, без имён пакетов), `orchestrator_config`, `role_requires_orchestrator(role)`; вердикт `--hook` содержит `orchestrator`; для ролей с `orchestrator_required` на уровне `enforce_from_level` и выше прямой вызов вне `allowed_prefix` запрещается (`decision: deny`, `HYAI-ORCH`), исключение — `contract.orchestrator_inline_reason`.
- `HYAI/core/agents/archetypes/coordinator.md`, `HYAI/core/agents/archetypes/planner.md` — раздел «Обязательное использование оркестратора»: исключения (`L0–L1`, одиночная задача с записью `orchestrator: inline`, среда без ensemble), шаги `team_create → team_tasks_add → team_spawn → team_merge → team_shutdown`, запрет вложенных команд и игнорирования `depends_on`. Каталогов `HYAI/core/agents/domains/coordinator.md` и `planner.md` нет — правило живёт в архетипах.
- `HYAI/core/agents/roles.yaml` — `orchestrator_required: true` у `coordinator-general`, `planner-general`, `coordinator-department`, `planner-department`.
- `HYAI/integrations/opencode/plugins/hyai-review.ts` — в `tool.execute.before` передаются `role` и `tool_names` (`HYAI_TOOL_NAMES` + текущий инструмент); вердикт `deny` бросает исключение (перехват); `chat.message` классифицирует сообщение и журналирует рекомендованную модель в metadata (`hyai_task_model`).
- Проекции пересобраны: `build_agents.py --write` (26 агентов, 18 навыков).

## Проверка

- `classify_action.py --hook`, четыре сценария (ensemble в `tool_names`):
  - `planner` + `edit` (L2) → `deny`: «HYAI-ORCH: задача уровня L2 должна выполняться через opencode-ensemble»;
  - `executor` + `edit` → `allow` (перехват только для ролей с `orchestrator_required`);
  - `planner` + `team_spawn` → `allow` (префикс `team_`);
  - `planner` + `edit` + `contract.orchestrator_inline_reason` → `allow` (обоснованный inline).
- `build_agents --write` → агентов 26; навыков 18.
- `frontmatter --check` → 388 файлов, проблем 0.
- `check_indexes` → 0; `check_links` → 0 битых (1453); `check_rules` → 464/0; `check_report` → 33/0; `whitespace` → 0; `check_domains` → 0; `check_manifest` → 0; `lint_terms` → 0; `assemble_agents --check` → актуален (203 строки); `check_model_coverage` → 0 проблем, 256 предупреждений.
- `python3 HYAI/tools/run_checks.py` → проверок 32; упало 0 (включая unittest: 164 теста).

## Открытые вопросы

- Список инструментов среды плагину недоступен напрямую: детекция включается, если хост передаёт `tool_names` (или переменную `HYAI_TOOL_NAMES`). Без этого `detect_orchestrator` вернёт `None` и перехват не сработает.
- Роль агента тоже передаётся хостом (`role` или `HYAI_AGENT_ROLE`); по умолчанию `executor`, для которого перехват не действует.
- Перехват решает классификатор (единый источник правил), плагин лишь бросает исключение по `deny`: дублировать правило в TypeScript не стали, чтобы не разошлись исключения (`inline`-обоснование, `L0–L1`).
- Хук `chat.model`, предложенный в постановке, в API плагинов отсутствует (V1 хуки: `chat.message`, `chat.params`, `chat.headers`, `tool.execute.before`); подбор модели поэтому только журналируется в `chat.message`, а `HYAI-ORCH-W01` фиксируется в паспорте, без автоматической проверки выбранной модели.
