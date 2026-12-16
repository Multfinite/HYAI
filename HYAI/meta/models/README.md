---
id: meta.models.readme
title: "HYAI/meta/models/ — шаблоны маршрутизации моделей"
type: meta
status: draft
authority: convention
visibility: internal
---

# Модели: шаблоны маршрутизации

Данные для выбора моделей по цене, осям и уровню задачи. Критерии выбора живут в политике
[`model-selection.md`](../../core/kernel/policies/model-selection.md).

- `routing.yaml` — шаблон: классы стоимости (`cost_classes`), требования ролей (`role_requirements`), подъём для ревью (`review_escalation`) и политика уровней (`task_level_policy`). Копируется в `./meta/models/routing.yaml` проекта.
- `task-levels.yaml` — уровни задач `L0`–`L4`: допустимые классы стоимости, необходимость ревью и `GUARD`, потолок осей.
- `task-types.yaml` — типы задач (`inspect`, `feature_impl`, `irreversible`, …) и их привязка к уровню.
- `task-model-map.yaml` — привязка `task_type` → уровень → `primary`/`fallback`/`preferred_models`; правило выбора внутри класса стоимости (`resolve_model`).
