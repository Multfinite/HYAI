---
id: meta.policies.security
title: "Политика безопасности проекта (шаблон)"
type: policy
status: draft
authority: convention
visibility: internal
---

# Политика безопасности проекта

Шаблон: скопируйте в `meta/policies/security.md` своего проекта и отметьте действующие правила.
До заполнения действует `read_only` (`GUARD`).

## Действующие правила

Отметьте включённые (по умолчанию — только `read_only`):

- [ ] `read_only` — только чтение, без изменений;
- [ ] `sandbox` — изменения только в `./sandbox/**`;
- [ ] `dry_run` — показывать план до выполнения;
- [ ] `confirm_destructive` — спрашивать перед удалением/перезаписью;
- [ ] `confirm_network` — спрашивать перед сетевыми запросами;
- [ ] `confirm_publish` — спрашивать перед публикацией/отправкой;
- [ ] `full_access` — полный доступ (ответственность на пользователе).

## Классы действий под ревью

Классы, для которых обязателен ревьюер принципов, задаются `review_trigger_classes`
в `HYAI/core/agents/roles.yaml`; условия пропуска — `review_skip_conditions` там же.
