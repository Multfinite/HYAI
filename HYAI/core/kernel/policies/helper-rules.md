---
id: kernel.policy.helper-rules
title: "HELPER: правила согласованности отчётов"
type: policy
status: approved
authority: invariant
visibility: internal
version: "1.0"
updated: "2026-12-16"
---

# HELPER — правила согласованности отчётов

Правила проверяют, что заявленный статус отчёта не расходится с фактическими артефактами, данными задач и содержимым самого отчёта.

`HYAI-HELPER-R01`. Отчёт с `status: done`, но без файлов в `expected_artifacts` — нарушение (warning).
`HYAI-HELPER-R02`. Пустой раздел «Открытые вопросы» в отчёте, но `replan_reason` не пуст — нарушение (warning).
`HYAI-HELPER-R03`. В отчёте `escalations: 0`, но содержимое отчёта упоминает эскалации — нарушение (warning).
