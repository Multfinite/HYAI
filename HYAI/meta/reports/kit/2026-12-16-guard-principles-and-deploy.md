---
id: report.kit.2026-12-16-guard-principles-and-deploy
title: "Принцип GUARD, триггерное ревью принципов и деплой HYAI"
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

# Принцип GUARD, триггерное ревью принципов и деплой HYAI

## Задача

Добавить пятый принцип `GUARD` и порядок приоритета принципов; усилить проверки `HELPER`
(`HYAI-HELPER-R01..R03`) и `3D` (`check_hardcoded_logic.py`); ввести триггерный механизм проверки
действий на соответствие принципам (классы триггеров, роль `principles-reviewer`, чек-лист,
классификатор, шаблон отчёта, раздел в `RELATIONS.md`); затем собрать пакет деплоя: плагин
`hyai-review.ts`, контракт `classify_action.py --hook`, локализацию имён агентов
`HYAI/{ROLE}/{ZONE}`, скилл и скрипт деплоя (проектный и глобальный).

## Что сделано

- `HYAI/core/kernel/principles.md` — добавлен пятый принцип `GUARD` (Governance Under Asked Rules & Defaults), раздел «Приоритет принципов», обновлены заголовок и версия (2.1).
- `HYAI/core/kernel/policies/helper-rules.md` — создан: определения `HYAI-HELPER-R01..R03` (согласованность статуса, артефактов, открытых вопросов и эскалаций).
- `HYAI/meta/schema/rule-ids.yaml` — зарегистрирован класс `HELPER-R` у владельца `HYAI`.
- `HYAI/core/kernel/policies/README.md` — строка `helper-rules.md` в таблице, «десять файлов».
- `HYAI/tools/check_report.py` — добавлены предупреждения `HYAI-HELPER-R01..R03` (не роняют rc, выводятся отдельно).
- `HYAI/tools/check_hardcoded_logic.py` — создан: ищет упорядоченные сравнения с числовыми порогами и списки доменов/путей в коде.
- `HYAI/core/agents/roles.yaml` — роль `principles-reviewer`, секции `review_trigger_classes` и `review_skip_conditions`.
- `HYAI/core/agents/skills/principle-check/SKILL.md` — создан: вход, чек-лист по принципам, формат вердикта, правило частоты.
- `HYAI/core/agents/RELATIONS.md` — раздел «Проверка соответствия принципов» (когда, кто, как, частота).
- `HYAI/tools/classify_action.py` — создан: классификация действия по `review_trigger_classes`, контракт `--hook` (вход/выход JSON), состояние `pre_approved` в `.opencode/hyai-review-state.json`.
- `HYAI/meta/reports/principle-review.md` — создан шаблон отчёта ревьюера; упомянут в `HYAI/meta/reports/README.md`.
- `HYAI/meta/policies/security.md` и `README.md` — созданы: шаблон политики безопасности проекта для `GUARD`.
- `HYAI/integrations/opencode/plugins/hyai-review.ts` — создан плагин: перехват `tool.execute.before`, вызов `classify_action.py --hook`, блокировка `deny`/`ask`, поиск `HYAI_ROOT` (env, `.hyai-root`, `./HYAI`).
- `HYAI/core/agents/i18n/en.yaml`, `ru.yaml`, `README.md` — словари локализации ролей и зон.
- `HYAI/tools/build_agents.py` — флаг `--locale`: описание агента в формате `HYAI/{ROLE}/{ZONE}` из словаря; имена файлов не меняются.
- `HYAI/core/shared/skills/deploy/SKILL.md` — создан скилл деплоя (проектный/глобальный, GUARD-вопросы, что не делает).
- `HYAI/tools/deploy.py` — создан: проектный деплой копиями (плагин, агенты с локалью, скиллы, шаблон политики, маркер `.hyai-root`), глобальный — симлинками с откатом на копию при запрете симлинков.
- `HYAI/core/agents/README.md` — упомянут каталог `i18n/`.
- Проекции пересобраны: `build_agents.py --write` (26 агентов, 18 навыков) и `build_skills.py --write` (63 навыка в 2 корнях).

## Проверка

- `python3 HYAI/tools/build_agents.py --check` → актуально: 44 файлов; устаревших: 0.
- `python3 HYAI/tools/build_skills.py --check` → навыки актуальны (63 в каждом из 2 корней).
- `python3 HYAI/tools/assemble_agents.py --check` → `AGENTS.md` актуален (203 строк).
- `python3 HYAI/tools/frontmatter.py --check` → файлов: 382; проблемных: 0.
- `python3 HYAI/tools/check_indexes.py` → проблем: 0.
- `python3 HYAI/tools/check_links.py` → 0 битых (проверено 1438).
- `python3 HYAI/tools/check_report.py` → отчётов: 29; проблем: 0; предупреждений: 0.
- `python3 HYAI/tools/check_rules.py` → правил: 463; ссылок: 346; проблем: 0.
- `python3 HYAI/tools/whitespace.py` → проблем: 0.
- `python3 HYAI/tools/lint_terms.py`, `check_decisions.py`, `check_domains.py`, `check_manifest.py` → 0 проблем.
- `check_hardcoded_logic.py` → 16 находок в существующем коде (пороги `len(...) > 64`, `rc > 1`, пути в `check_indexes.py`/`_shared.py`); в `run_checks.py` не подключён.
- `deploy.py --scope project --project-root <временный каталог> --locale ru` → плагин 1, агентов 13, навыков 71; описания агентов вида `HYAI/Координатор/Отдел`; временный каталог после проверки удалён.

## Открытые вопросы

- Переименование файлов агентов в схему `HYAI-{ROLE}-{ZONE}.md` не выполнено: оно меняет id агентов, на которые ссылаются `ensemble-team` и инструменты команды. Локализованное `HYAI/{ROLE}/{ZONE}` сейчас только в `description`.
- `check_hardcoded_logic.py` не включён в `run_checks.py`: на текущем коде 16 находок-кандидатов, большинство из которых легитимны. Нужно решение о базовой линии (YAML-список исключений) или правке кода.
- Скилл деплоя размещён в `HYAI/core/shared/skills/deploy/` (источник проекции), а не в `HYAI/core/skills/deploy/` из постановки: каталог `core/skills` не входит в сборку навыков.
