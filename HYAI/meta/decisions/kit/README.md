---
id: meta.decisions.kit
title: "Решения о каркасе"
type: meta
status: approved
authority: contract
visibility: internal
version: "2.3"
updated: "2026-12-03"
---

# Решения о каркасе

Префикс `KIT`. Формат файла: `KIT-NNNN-<slug>.md`. Бюджет — 120 строк (`HYAI-DEC-11`).

| ID | Название | Статус |
| --- | --- | --- |
| [`KIT-0001`](KIT-0001-agent-entrypoint-structure.md) | Структура общего входа агента | approved |
| [`KIT-0002`](KIT-0002-core-process-narration.md) | Общее правило озвучивания этапов в ядре | approved |
| [`KIT-0003`](KIT-0003-picture-domain.md) | Самодостаточный домен `picture` | approved |
| [`KIT-0004`](KIT-0004-video-domain.md) | Самостоятельный домен `video` для temporal continuity, звука и монтажа | approved |
| [`KIT-0005`](KIT-0005-parallel-execution.md) | Общее правило параллельного выполнения и очереди удалённых задач | approved |
| [`KIT-0006`](KIT-0006-cartography-domain.md) | Самостоятельный домен cartography для планетарного атласа и векторных карт | approved |

| [KIT-0007](KIT-0007-ear-evidence-extension.md) | Совместимое доменное дополнение ear/1 без изменения общего движка | review |

| [`KIT-0008`](KIT-0008-skills-projection.md) | Навыки Agent Skills как генерируемая проекция доменов и профилей | approved |

| [`KIT-0009`](KIT-0009-tool-skills.md) | Навыки внешних инструментов: по серверу и по пространству данных | approved |
| [`KIT-0010`](KIT-0010-run-checks-scope.md) | Проверки соразмерны правке: полный run_checks только по необходимости | approved |
| [`KIT-0011`](KIT-0011-agent-projections-from-role-matrix.md) | Агенты OpenCode и Claude как полная проекция матрицы ролей | review |
| [`KIT-0012`](KIT-0012-ensemble-team-procedure.md) | Инструментальный процесс создания ensemble-команды координатором | review |
| [`KIT-0013`](KIT-0013-skills-both-roots.md) | Проекции навыков в обоих корнях: синхронная сборка и проверка | approved |
| [`KIT-0014`](KIT-0014-model-selection-policy.md) | Политика MOD: выбор и динамическая смена моделей для ролей агентов | review |
| [`KIT-0015`](KIT-0015-coordinator-delegation-policy.md) | Политика DEL: координатор — диспетчер, а не исполнитель | review |
| [`KIT-0016`](KIT-0016-wait-ci-watcher.md) | Ожидание процессов: подписка вместо фиксированного sleep | approved |
| [`KIT-0017`](KIT-0017-role-axis-matrix.md) | Матрица требований по осям и глобальный критерий минимума стоимости | review |
| [`KIT-0018`](KIT-0018-concurrency-layers.md) | Разграничение слоёв параллельности: hardware/software, agent/LLM infrastructure, пользователь | review |
