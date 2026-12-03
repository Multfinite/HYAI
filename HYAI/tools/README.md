---
id: tools.readme
title: "HYAI/tools/ — встроенные движки проверок"
type: tool
status: approved
authority: contract
visibility: internal
version: "1.1"
updated: "2026-12-03"
---

# Движки

Это **встроенные** движки каркаса: общие для всех проектов и обновляемые вместе с `HYAI/core`.
Свои проверки конкретный проект кладёт в `./tools` корня репозитория, данные — в `./meta`.
Неприкосновенно одно — `3D`: движок не знает предметной области, поэтому новый домен, профиль или правило не должны требовать правки Python.

Каждый скрипт — самостоятельный файл с `--root` и `--json`, зависимость только `PyYAML`. Ни один движок не знает имён доменов: пути, перечисления и списки читаются из [`../meta/manifest.yaml`](../meta/manifest.yaml) и доменных схем (`3D`, `KIT-INV-01`).

| Файл | Что проверяет | Данные откуда |
| --- | --- | --- |
| [`_shared.py`](_shared.py) | Резолвер «путь → домен», слияние профилей, обход файлов | — |
| [`frontmatter.py`](frontmatter.py) | Обязательные поля, enum, значения чужого домена | `meta/schema/`, `core/domains/*/schema/` |
| [`check_links.py`](check_links.py) | Ссылки `.md → .md` и `.md → код` | `meta/lint/links.json` |
| [`whitespace.py`](whitespace.py) | Хвостовые пробелы, концовка файла | `meta/lint/whitespace.json` |
| [`lint_terms.py`](lint_terms.py) | Термины и паттерны в тексте и в коде | `meta/lint/terms/*.json` |
| [`check_decisions.py`](check_decisions.py) | Решения: области, префиксы, `affects`, индекс | `decisions` манифеста |
| [`check_report.py`](check_report.py) | Отчёты: домен, профиль, вид, разделы, индекс | `report` манифеста |
| [`check_domains.py`](check_domains.py) | Полнота домена и профиля, зоны, чистота движков | `domains` манифеста |
| [`check_manifest.py`](check_manifest.py) | Версия формата, зоны одобрения, права в профилях | манифест |
| [`check_indexes.py`](check_indexes.py) | README каталогов, реестры, пути манифеста | `paths`, `registry` |
| [`assemble_agents.py`](assemble_agents.py) | Сборка и дрейф `AGENTS.md` | `core/kernel/agents.md`, `domains/*/agents.md` |
| [`resolve_access.py`](resolve_access.py) | Вердикт «роль × призма» и карта понимания | `domains/*/schema/access.yaml` |
| [`lint_scopes.py`](lint_scopes.py) | Секреты без носителя, закрытое в открытой выгрузке | `access.yaml` → `checks` |
| [`build_export.py`](build_export.py) | Сборка проекций по пресетам | `access.yaml` → `export.presets` |
| [`build_skills.py`](build_skills.py) | Сборка навыков Agent Skills, копия авторских навыков и дрейф обоих корней (`skills.out`) | `skills` манифеста, `profile.yaml`, `policy.md`, `shared/templates/skill-*`, `shared/skills/*/SKILL.md` |
| [`run_checks.py`](run_checks.py) | Конвейер: сборка + ядро + домены + проект | `validation` манифеста |
| [`wait_ci.py`](wait_ci.py) | Ожидание GitHub Actions run: опрос до завершения без фиксированного `sleep` | `HYAI-INT-32`; утилита, не проверка |

## Ожидание процессов

`wait_ci.py` - утилита, не проверка. Обязательна, если у среды нет штатного
watcher'а (`HYAI-INT-32`): короткий опрос до смены состояния вместо
фиксированного `sleep` на предполагаемую длительность.

```bash
python3 HYAI/tools/wait_ci.py --repo Multfinite/FlowPlant-Emulator 47096496519
```

Коды: `0` - run успешен, `1` - run неуспешен, `2` - таймаут или ошибка API.

## Запуск

```bash
python3 HYAI/tools/run_checks.py            # весь конвейер
python3 HYAI/tools/check_domains.py --json  # одна проверка, машинный вывод
```

Тесты движков — [`tests/`](tests/README.md); они не зависят от рабочего дерева: каждый работает на одноразовой копии каркаса.
