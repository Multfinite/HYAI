---
id: decision.kit.KIT-0012
title: "Инструментальный процесс создания ensemble-команды координатором"
type: decision
status: review
authority: convention
visibility: internal
scope: kit
affects_domains: []
affects:
  - "HYAI/core/kernel/workflows/team.md"
  - "HYAI/core/agents/archetypes/coordinator-policies/ensemble-team.md"
  - ".opencode/agents"
  - ".claude/agents"
supersedes: null
---

# KIT-0012. Инструментальный процесс создания ensemble-команды координатором

## Решение

Координатор верхнего уровня (`Coordinator | General`) получает в системный промпт
политику `HYAI/core/agents/archetypes/coordinator-policies/ensemble-team.md`: порядок
вызовов `team_create` → `team_spawn` → `team_tasks_add` → `team_status`/`team_results`
→ `team_message` → `team_shutdown`/`team_merge`/`team_cleanup`, точные id агентов
для верхнего уровня, отдела и рядовых и требование разворачивать только роли по графу.
`team.md` WF-02 указывает на эту политику. Статус `approved` ставит владелец.

## Почему

В трёх разобранных сессиях лид знал роль «КВУ» только из текста запроса: в сгенерированном
агенте не было привязки к инструментам `team_*`, поэтому команда создавалась нестабильно,
с прямыми связями сверх графа и без воспроизводимого порядка. Прототип 2026-11-28 показал,
что `team_create` и `team_spawn({ agent: 'Coordinator ｜ Department' })` работают и что
подчинённый читает свою роль из системного промпта.

## Последствия

- Стало проще: у КВУ есть один проверяемый регламент создания команды и отделов.
- Стало невозможно: создать команду только логическим объявлением, если инструменты доступны;
  разворачивать всю матрицу ролей сразу; подписываться от имени владельца.
- Проверка: `build_agents.py --check` (дрейф 0), наличие раздела «Создание команды Ensemble»
  и вызовов `team_create` в `Coordinator ｜ General.md`, прототип спавна `team_status`.
