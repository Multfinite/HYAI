---
id: report.kit.2026-12-16-planning-metrics
title: "Метрики качества планирования"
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

# Метрики качества планирования

## Задача

Создать единый контракт задачи (обязательные поля), сценарий перепланирования, правила параллельного выполнения и владения файлами, метрики качества планирования, профили сложности и режим SDD; затем пересобрать проекции агентов и прогнать проверки каркаса.

## Что сделано

- `HYAI/core/agents/skills/task-contract/SKILL.md` — создан: обязательные поля контракта задачи (`goal`, `non_goals`, `domain`, `profile`, `sources`, `outputs`, `acceptance`, `contour`, `stop_conditions`, `parallel_safe`, `complexity_profile`).
- `HYAI/core/agents/domains/replanning.md` — создан: сценарий перепланирования (причина, инициатор, шаги, запреты).
- `HYAI/core/agents/domains/sdd.md` — создан: режим оркестрации SDD (свежий субагент на задачу, двухэтапное ревью).
- `HYAI/core/agents/RELATIONS.md` — добавлен раздел «Параллельное выполнение и владства файлами»: инвариант владения, признак `parallel_safe`, волновая диспетчеризация.
- `HYAI/core/agents/roles.yaml` — добавлен профиль сложности `complexity_profiles` (`light`, `standard`, `deep`); для ролей `planner-general` и `planner-department` summary упомянут SDD.
- `HYAI/core/agents/domains/README.md` — добавлены ссылки на `replanning.md` и `sdd.md`.

## Проверка

- `python3 HYAI/tools/build_agents.py --write`
- `python3 HYAI/tools/run_checks.py`

## Открытые вопросы

- Профиль сложности выбирает планировщик по умолчанию в зависимости от размера эпика; связь полей контракта и профилей зафиксировать отдельным решением.

## Метрики

| Метрика | Что означает | Как считается |
| --- | --- | --- |
| `decomposition_depth` | Средняя глубина декомпозиции (уровней от цели до исполняемого шага) | Сумма глубин / число задач |
| `replan_count` | Сколько раз план менялся после старта исполнения | Число записей `replan_reason` |
| `escalation_rate` | Доля задач, дошедших до эскалации к ГЛАВЕ ОТДЕЛа | Эскалации / всего задач |
| `first_action_latency` | Время от постановки цели до первого исполняемого шага | Метка времени |

## Правила

- Метрики не являются KPI для наказания: они нужны для настройки правил планирования.
- Если `replan_count` растёт, планировщик обязан указать в отчёте, какой именно аспект плана оказался неверным.
