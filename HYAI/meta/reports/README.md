---
id: hyai.reports.readme
title: "HYAI/meta/reports/ — отчёты по областям"
type: meta
status: approved
authority: contract
visibility: internal
version: "2.4"
updated: "2026-11-07"
---

# Отчёты

Отчёт — единственный след работы, который читает следующая сессия. Чат не след: он не переживает контекст.

## Структура

| Каталог | Что | Область |
| --- | --- | --- |
| [`kit/`](kit/) | изменения каркаса: домены, профили, проверки | `kit` |
| [`software/`](software/) | работа с кодом | `software` |
| [`docs/`](docs/) | работа с документами и схемами | `docs` |
| [`narrative/`](narrative/) | работа с миром и текстом | `narrative` |
| [`picture/`](picture/) | генерация изображений, конвейеров звеньев и серий через промпт | `picture` |
| [`video/`](video/) | планирование, continuity, звук, швы, сегменты и монтаж | `video` |
| [`cartography/`](cartography/) | планетарные атласы, spatial layers и векторные карты | `cartography` |
| [`plans/`](plans/README.md) | планы и матрицы, которые не являются отчётами о работе | — |
| [`archive/`](archive/README.md) | старое, сохранённое для истории | — |

Отчёты **общие внутри домена**: профиль работает на территории домена, поэтому `code`, `architect` и `analysis` пишут в один каталог `software/`. Разделение профилей видно в поле `profile`, а не в пути (`HYAI-ART-01`).

## Индекс

| Отчёт | Домен | Профиль | Вид |
| --- | --- | --- | --- |
| [`2026-10-26-agent-token-optimization.md`](kit/2026-10-26-agent-token-optimization.md) | `kit` | `kit/domain-builder` | `analysis` |
| [`2026-10-26-compact-agent-bootstrap.md`](kit/2026-10-26-compact-agent-bootstrap.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-10-26-followup-agent-optimization.md`](kit/2026-10-26-followup-agent-optimization.md) | `kit` | `kit/domain-builder` | `analysis` |
| [`2026-10-26-bootstrap-pointer-consolidation.md`](kit/2026-10-26-bootstrap-pointer-consolidation.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-10-28-process-step-narration.md`](kit/2026-10-28-process-step-narration.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-10-28-picture-domain-analysis.md`](kit/2026-10-28-picture-domain-analysis.md) | `kit` | `kit/domain-builder` | `analysis` |
| [`2026-10-28-picture-domain-implementation.md`](kit/2026-10-28-picture-domain-implementation.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-10-28-picture-data-root-separation.md`](kit/2026-10-28-picture-data-root-separation.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-10-29-video-domain-analysis.md`](kit/2026-10-29-video-domain-analysis.md) | `kit` | `kit/domain-builder` | `analysis` |
| [`2026-10-29-video-domain-implementation.md`](kit/2026-10-29-video-domain-implementation.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-10-29-parallel-execution-rule.md`](kit/2026-10-29-parallel-execution-rule.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-11-01-cartography-domain-implementation.md`](kit/2026-11-01-cartography-domain-implementation.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-11-04-handoff-page.md`](picture/2026-11-04-handoff-page.md) | `picture` | `picture/pipeline` | `task` |
| [`2026-11-07-action-output-protocol.md`](kit/2026-11-07-action-output-protocol.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-11-07-body-refs-and-manual-photoreal.md`](picture/2026-11-07-body-refs-and-manual-photoreal.md) | `picture` | `picture/pipeline` | `task` |
| [`2026-11-07-picture-precall-context.md`](kit/2026-11-07-picture-precall-context.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-11-23-literary-agents-and-claude-skills.md`](kit/2026-11-23-literary-agents-and-claude-skills.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-11-26-uml-14-diagrams.md`](docs/2026-11-26-uml-14-diagrams.md) | `docs` | `docs/diagrams` | `task` |
| [`2026-11-27-run-checks-scope.md`](kit/2026-11-27-run-checks-scope.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-11-28-agent-projections-from-role-matrix.md`](kit/2026-11-28-agent-projections-from-role-matrix.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-11-30-opencode-skills-run-checks-sync.md`](kit/2026-11-30-opencode-skills-run-checks-sync.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-11-30-model-selection-policy.md`](kit/2026-11-30-model-selection-policy.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-12-01-coordinator-delegation-policy.md`](kit/2026-12-01-coordinator-delegation-policy.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-12-16-planning-metrics.md`](kit/2026-12-16-planning-metrics.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-12-16-guard-principles-and-deploy.md`](kit/2026-12-16-guard-principles-and-deploy.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-12-16-model-selection-patch.md`](kit/2026-12-16-model-selection-patch.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-12-16-task-taxonomy.md`](kit/2026-12-16-task-taxonomy.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-12-16-task-model-map.md`](kit/2026-12-16-task-model-map.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-12-16-orchestrator-mandatory.md`](kit/2026-12-16-orchestrator-mandatory.md) | `kit` | `kit/domain-builder` | `task` |

Новый отчёт обязан появиться в этой таблице (`HYAI-ART-13`): `check_report.py` сверяет индекс с файловой системой.

## Шаблоны

- [`principle-review.md`](principle-review.md) — форма отчёта ревьюера соответствия принципам (`skills/principle-check`, триггеры `review_trigger_classes`).

| [2026-11-08-cepi-method.md](picture/2026-11-08-cepi-method.md) | picture | picture/pipeline | task — CEPI: нормы, шаблоны, протокол и29тестов |

| [2026-11-08-ear-remediation-transfer.md](kit/2026-11-08-ear-remediation-transfer.md) | kit | picture/remediation | review |
| [2026-12-04-llm-pricing-tools-architecture.md](software/2026-12-04-llm-pricing-tools-architecture.md) | software | software/architect | review |
| [2026-12-04-llm-pricing-tools-implementation.md](software/2026-12-04-llm-pricing-tools-implementation.md) | software | software/code | review |
| [`2026-12-04-role-axis-matrix.md`](kit/2026-12-04-role-axis-matrix.md) | `kit` | `kit/domain-builder` | `task` |
| [`2026-12-08-n4d-vrm-handoff.md`](software/2026-12-08-n4d-vrm-handoff.md) | `software` | `software/code` | `task` |
