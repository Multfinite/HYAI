---
id: meta.reports.principle-review
title: "Отчёт проверки принципов"
type: meta
status: review
authority: contract
visibility: internal
---

# Отчёт проверки принципов

Форма отчёта ревьюера соответствия принципам (`skills/principle-check/SKILL.md`).
Заполняется по триггерам `review_trigger_classes` из `HYAI/core/agents/roles.yaml`.

- `action_description`: ...
- `trigger_class`: irreversible | cross_scope | policy_change | first_run | uncertain
- `reviewer`: principles-reviewer | auditor-department | auditor-general | planner-department
- `verdict`: pass | fail
- `findings`: (список: принцип, важность, сообщение)
- `next_action`: proceed | return_to_agent | escalate_to_user
- `pre_approved_until`: <session-id>  # если pass — класс закрыт на сессию
