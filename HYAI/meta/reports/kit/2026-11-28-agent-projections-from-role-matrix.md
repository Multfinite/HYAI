---
id: report.kit.2026-11-28-agent-projections-from-role-matrix
title: "Агенты как полная проекция матрицы ролей"
type: report
report_kind: task
domain: kit
profile: kit/domain-builder
status: review
authority: none
visibility: internal
date: "2026-11-28"
workflow: task
decisions: [KIT-0011, KIT-0012]
---

# Агенты как полная проекция матрицы ролей

## Задача

Убрать все текущие кастомные роли в `.opencode/agents` и `.claude/agents`, затем собрать агентов
заново по каждому набору матрицы `HYAI/core/agents/roles.yaml`: 12 ролей и 8 пар
«архетип × тип работы». Готовность: удалено 56 файлов, сгенерировано 24 агента и 18 навыков,
у каждого агента есть корректный тип (`mode`), дрейф сборки отсутствует.

## Что сделано

- `Q:\Temp\Multfinite\opencode\agents-backup-20261128\` — бэкап 56 удалённых файлов с манифестом SHA-256; создан до удаления.
- `.opencode/agents` (28 файлов) и `.claude/agents` (28 файлов) — удалены все кастомные агенты: 40 отслеживаемых через `git rm`, 16 неотслеживаемых через `unlink`. Каталоги перед сборкой пусты [В].
- `HYAI/tools/build_agents.py` — в `agent_text()` добавлен frontmatter: `description` из `name` + `summary` матрицы, `mode: primary` для `coordinator-general` и `mode: all` для остальных 11 ролей. Префикс `hyai-` убран, имя файла строится из `name` с заменой `|` на U+FF5C. Router экранирует `|` в таблице и кодирует ссылки через `quote()`. Запись проекций переведена на `newline=""`, чтобы Windows не переводил `\n` в CRLF и не создавал ложный дифф 18 файлов навыков. Источник правки — генератор, не сгенерированные файлы.
- `HYAI/core/agents/roles.yaml` — имена переведены в формат `<Роль> | <Уровень>`: `Coordinator | General`, `Planner | General`, `Auditor | General`, `Seeker | General`, `Coordinator | Department`, `Reviewer | Executor` и т. д. Уровни: `General` (`high`), `Department` (`head`), `Executor` (`self`). Поле `id` матрицы служебное (`coordinator-general`, `auditor-department`, `reviewer-executor`); имя файла и id агента OpenCode равны `name` с полноширинным `｜` (U+FF5C) вместо ASCII `|`, например `Coordinator ｜ General.md`. Префикс `hyai-` убран: OpenCode V2 берёт отображаемое имя из id и не поддерживает отдельное поле `name`, поэтому это единственный способ получить в селекторе `Coordinator ｜ General`.
- `.opencode/agents` и `.claude/agents` — пересобраны: по 12 агентов в каждом корне; 8 навыков + router в каждом корне. Все 24 агента имеют валидный frontmatter; `primary` только у двух `Coordinator ｜ General.md` [В].
- `HYAI/core/agents/archetypes/coordinator-policies/ensemble-team.md` и `README.md` каталога — политика с порядком вызовов `team_*`, id агентов верхнего уровня, отдела и рядовых, воротами готовности; включается в системный промпт `Coordinator | General` и `Coordinator | Department` генератором. `archetypes/README.md` обновлён индексом уточнений.
- `HYAI/core/kernel/workflows/team.md` — WF-02 указывает на эту политику как на порядок вызовов при доступных инструментах `team_*`.
- `HYAI/meta/decisions/kit/KIT-0011-agent-projections-from-role-matrix.md` и `HYAI/meta/decisions/kit/KIT-0012-ensemble-team-procedure.md` — решения созданы со статусом `review` (утверждение за владельцем).
- Прототип 2026-11-28 [В]: `team_create({name:'kvu-probe'})` → `team_spawn({agent:'Coordinator ｜ Department', model:'opencode-go/hy4-flash-free', worktree:false})` → `team_status` показал слот с agent `Coordinator ｜ Department` → подчинённый сообщил свою роль → `team_shutdown`, `team_cleanup`. Файлы не менялись.

## Проверка

| Проверка | Команда | Результат |
| --- | --- | --- |
| Пересборка | `python HYAI/tools/build_agents.py --write` | «агентов: 24; навыков: 18»; при сменах имён удалено устаревших 22, затем 16, затем 24; финальный проход — 0 |
| Дрейф проекций | `python HYAI/tools/build_agents.py --check` | 42 файла, дрейф 0 |
| Бэкап | `manifest.json`, 56 записей SHA-256 | 56 файлов скопированы до удаления |
| Frontmatter 24 агентов | разбор первых двух `---` блоков | `description` у всех 24; `mode=primary` только `Coordinator ｜ General` в двух корнях, остальные `all` |
| Схема frontmatter | `python HYAI/tools/frontmatter.py --check` | 347 файлов, ошибок 0 (каталоги агентов в `skip_prefixes`) |
| Пробелы | `git diff --check` | ошибок нет; после правки `newline=""` предупреждений CRLF→LF нет |
| Процедура ensemble | прототип `team_create`/`team_spawn`/`team_status`/`team_shutdown`/`team_cleanup` | слот с agent `Coordinator ｜ Department`, role прочитана, команда закрыта |
| Содержимое агента | поиск в `Coordinator ｜ General.md` | раздел «Создание команды Ensemble» и вызовы `team_create` присутствуют |
| Полный конвейер | `python HYAI/tools/run_checks.py` | не запускался: правка ограничена генератором и его проектными выходами; адресных проверок достаточно (`HYAI-INT-31`) |

## Открытые вопросы

- `Q-KIT-11` — не проверен прототип спавна: нужно запустить `Coordinator ｜ Department` через `subagent`/`team_spawn` на дешёвой модели и подтвердить, что `mode: all` принимается рантаймом. Без этого приёмка типа агента неполная.
- `Q-KIT-12` — не задан `default_agent`; новая сессия не начнётся как `Coordinator ｜ General` автоматически. Нужно решение владельца: конфиг `.opencode/opencode.json` или ручной выбор агента в TUI.
- Статус `approved` для `KIT-0011` и настоящего отчёта ставит владелец (`HYAI-PERM-N05`).
