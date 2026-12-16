---
id: report.kit.2026-12-16-model-selection-patch
title: "Патч системы выбора моделей: cost_class, цены и синхронизация"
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

# Патч системы выбора моделей

## Задача

Привязать критерии выбора моделей только к моделям (рейтинги и цена за 1M токенов), без провайдеров и подписок; вынести данные о моделях в `HYAI/meta/reference/`, правила — в `HYAI/core/`; добавить `llm-pricing.yaml`, `pricing_ref` в классификацию, шаблон `routing.yaml`, переписать `model-selection.md`, дополнить `GUARD` вопросом о ценовом классе, добавить `model_tier_default` ролям, создать `sync_model_data.py`, навык синхронизации, `resolve_model_constraints` в `classify_action.py` и валидатор покрытия.

## Что сделано

- `HYAI/meta/reference/llm-pricing.yaml` — создан: 500 записей (499 моделей canonical-списка + `deepseek-v4.1-flash-1214`), поля `input/output/cached_per_1m_usd`, `cost_class`, `source`, `checked_at`, `notes`. Стартовый снимок владельца для 9 моделей; остальные — `null`/`unknown`.
- `HYAI/meta/reference/llm-classification.yaml` — у всех 499 моделей добавлен `pricing_ref`; оси `IQ/RSN/FAC/SAF` заполнены для 8 присутствующих моделей из снимка (0–10).
- `HYAI/meta/reference/llm-classification.md` — пояснение про `pricing_ref`, дата обновления.
- `HYAI/meta/reference/environment-quotas.md` — создан: снимок квот и ценовых окон сервисов, вынесен из политики.
- `HYAI/meta/reference/README.md` — добавлены `llm-pricing.yaml` и `environment-quotas.md`.
- `HYAI/meta/models/routing.yaml` и `README.md` — созданы: `cost_classes` (very_low/low/mid/high по цене за 1M), `role_requirements` (cost_class + min_axes), `review_escalation`.
- `HYAI/core/kernel/policies/model-selection.md` — переработан: источники данных, критерии выбора (cost_class → оси → доступность → минимум цены), `HYAI-MOD-14..16`, `HYAI-MOD-19`, `HYAI-MOD-21` и §9.7 переписаны на ценовые классы; снимок квот вынесен; провайдеры из критериев убраны.
- `HYAI/core/kernel/principles.md` — в `GUARD` добавлен вопрос о ценовом классе (`very_low/low/mid/high`, по умолчанию `low`, ответ в `./meta/policies/budget.md`).
- `HYAI/core/agents/roles.yaml` — каждой роли добавлен `model_tier_default`.
- `HYAI/tools/sync_model_data.py` — создан: OpenRouter → цены, класс по порогам `routing.yaml`, `--dry-run`, `--force`, сохранение существующих записей.
- `HYAI/core/agents/skills/sync-model-data/SKILL.md` — создан навык синхронизации (назначение, когда, шаги, `GUARD`).
- `HYAI/tools/classify_action.py` — добавлены `load_routing` и `resolve_model_constraints`; вердикт `--hook` содержит `model_constraints`.
- `HYAI/integrations/opencode/plugins/hyai-review.ts` — выводит ограничения по модели в сообщении `ask`.
- `HYAI/tools/check_model_coverage.py` — создан валидатор покрытия; зарегистрирован в `validation.core` манифеста.
- `HYAI/core/agents/README.md` — список навыков дополнен `principle-check`, `sync-model-data`.

## Проверка

- `python3 HYAI/tools/sync_model_data.py --dry-run` → OpenRouter доступен, отчёт: моделей 500, обновлено 235 (в dry-run), сохранено 8, без цены 256 (ничего не записано).
- `python3 HYAI/tools/check_model_coverage.py` → canonical 499; pricing 500; classification 499; проблем 0.
- `python3 HYAI/tools/build_agents.py --write` → агентов 26; навыков 18.
- `python3 HYAI/tools/frontmatter.py --check` → файлов 385; проблемных 0.
- `python3 HYAI/tools/check_indexes.py` → проблем 0.
- `python3 HYAI/tools/check_links.py` → 0 битых (проверено 1446).
- `python3 HYAI/tools/check_rules.py` → правил 463; ссылок 346; проблем 0.
- `python3 HYAI/tools/check_report.py` → отчётов 30; проблем 0.
- `python3 HYAI/tools/whitespace.py` → проблем 0.
- `python3 HYAI/tools/lint_terms.py` → 35 правил; ошибок 0.
- `python3 HYAI/tools/assemble_agents.py --check` → `AGENTS.md` актуален (203 строк).
- Провайдеры в критериях: `model-selection.md` (после переноса снимка), `routing.yaml`, `roles.yaml` имён провайдеров/подписок не содержат.

## Открытые вопросы

- Значения осей из снимка (IQ 9, RSN 9, SAF 9) выходят за объявленные шкалы уровней (`IQ/RSN` 1..7, `SAF` 1..5) — снимок дан по шкале 0–10. Нужно решение: расширить шкалы или нормировать значения.
- Цены заполнены только для 9 моделей снимка; 491 модель ждёт `sync_model_data.py --force` или ручного ввода. OpenRouter в этой среде доступен.
- `deepseek-v4.1-flash-1214` есть в `llm-pricing.yaml`, но отсутствует в canonical-списке и классификации — оставлен как ручное дополнение.
- `model_tier_default` для ролей вне перечня задания выбран по аналогии: `head-department` → `mid`, `fixer-executor` → `very_low`, `principles-reviewer` → `low`, поисковики → `very_low`.
- `check_hardcoded_logic.py` (из прошлого пакета) по-прежнему не входит в `run_checks.py`: на существующем коде 16 находок-кандидатов.
