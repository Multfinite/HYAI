---
id: agents.i18n.readme
title: "Локализация имён агентов"
type: reference
status: draft
authority: convention
visibility: internal
---

# `i18n` — локализация имён агентов

Словари имён ролей и зон для отображения агента в формате `HYAI/{ROLE}/{ZONE}`.
Ключи `roles`/`zones` совпадают с `roles.yaml`; файл выбирается по локали
(`build_agents.py --locale <code>`, по умолчанию английский).

## Файлы

- `en.yaml` — английские имена.
- `ru.yaml` — русские имена.
