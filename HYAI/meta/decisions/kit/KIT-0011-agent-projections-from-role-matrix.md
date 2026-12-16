---
id: decision.kit.KIT-0011
title: "Агенты OpenCode и Claude как полная проекция матрицы ролей"
type: decision
status: review
authority: contract
visibility: internal
scope: kit
affects_domains: []
affects:
  - "HYAI/tools/build_agents.py"
  - ".opencode/agents"
  - ".claude/agents"
  - "HYAI/core/agents/roles.yaml"
supersedes: null
---

# KIT-0011. Агенты OpenCode и Claude как полная проекция матрицы ролей

## Решение

Все кастомные агенты в `.opencode/agents` и `.claude/agents` удалены. Вместо них
`HYAI/tools/build_agents.py` создаёт **полную проекцию матрицы** `HYAI/core/agents/roles.yaml`:
12 агентов по строкам «архетип × зона × тип работы» и 8 навыков по парам «архетип × тип работы»
в каждом корне. Каждый сгенерированный агент получает frontmatter с `description` из полей
`name` и `summary` матрицы и с полем `mode`: `primary` для `coordinator-general`, `all` для
остальных 11 ролей. Модель во frontmatter не задаётся — агент наследует модель сессии; слоты
переключаются через `team_message(model=...)`, как и раньше.

Имена полные и на английском: в `roles.yaml` поле `name` имеет вид `<Роль> | <Уровень>`.
Уровни: `General` для `high`, `Department` для `head`, `Executor` для `self`. Примеры:
`Coordinator | General`, `Planner | General`, `Auditor | General`, `Seeker | General`,
`Coordinator | Department`, `Reviewer | Executor`. Поле `id` в матрице остаётся служебным
(`coordinator-general`, `auditor-department`, `reviewer-executor`). В OpenCode имя файла и
id агента — это путь `<Роль>/<Уровень>.md`; при подключении каталога как `HYAI` агент в
селекторе называется `HYAI/Coordinator/General`. В Claude-проекции остаётся плоский
`Coordinator ｜ General.md`: ASCII `|` заменён на U+FF5C. Router экранирует `|` и кодирует
ссылки.

Выбор сделан владельцем 2026-11-28: удалять оба корня, считать набором 12 ролей и 8 навыков,
тип задавать frontmatter в генераторе, имена делать полными с суффиксами зоны. Статус
`approved` ставит только владелец.

## Почему

Сгенерированные агенты без frontmatter получают в OpenCode `mode: primary`, поэтому не могут
запускаться как сабагенты; все реальные команды спавнились с `agent=general`/`explore`, и роль
существовала только в тексте запроса. Параллельно в обоих корнях лежали 16 авторских агентов
старой таксономии, не связанной с матрицей. Ручная правка сгенерированных файлов невозможна:
они помечены MARKER и перезаписываются сборкой.

## Последствия

- Стало проще: роль из матрицы сразу доступна как тип агента; смена роли — пересборка из источника.
- Стало невозможно: использовать кастомного агента вне матрицы без отдельного решения и правки
  источника; ручная правка `hyai-*.md` будет обнаружена проверкой `build_agents.py --check`.
- В OpenCode id агента стал путём (`HYAI/Coordinator/General`); сессии, ссылавшиеся на
  старый `hyai/Coordinator ｜ General`, требуют перевыбора роли.
- Проверка: `python3 HYAI/tools/build_agents.py --write` (агентов: 24, навыков: 18),
  `python3 HYAI/tools/build_agents.py --check` (`drift: []`), разбор frontmatter 24 файлов
  (только `Coordinator ｜ General` — `primary`). Проверка прототипа спавна агента
  `Coordinator ｜ Department` — открытый вопрос.
