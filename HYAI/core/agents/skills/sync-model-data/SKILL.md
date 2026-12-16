---
id: agents.skills.sync-model-data
title: "Синхронизация данных о моделях"
type: reference
status: draft
authority: convention
visibility: internal
---

# Синхронизация данных о моделях

## Назначение

Обновление справочников `HYAI/meta/reference/llm-pricing.yaml` (цены за 1M токенов и `cost_class`) и `HYAI/meta/reference/llm-classification.yaml` (оси и `pricing_ref`) по данным OpenRouter и снимку владельца.

## Когда запускается

- По запросу пользователя («обнови цены моделей»).
- При обнаружении модели без цены или рейтинга (`cost_class: null`, `pricing_ref` без цены).
- По расписанию: раз в месяц.

## Шаги

1. Запустить `python3 HYAI/tools/sync_model_data.py` (или `--dry-run` для отчёта без записи).
2. Прочитать отчёт: сколько моделей обновлено, сколько сохранено, сколько осталось без цены.
3. Для моделей с `null` предложить пользователю заполнить вручную (или оставить `null` — это допустимо, пока цена неизвестна).
4. Проверить полноту: `python3 HYAI/tools/check_model_coverage.py`.
5. Проверить, что `cost_class` соответствует порогам `HYAI/meta/models/routing.yaml`.

## GUARD

Перед перезаписью существующих цен (флаг `--force`) спросить пользователя: уже записанные значения могли быть снимком владельца, а не публичным прайсом.

## Границы

- Не править `llm-models-canonical.yaml`: список имён — снимок инвентаря среды (`HYAI-MOD-01`).
- Не дублировать цены в `llm-classification.yaml`: там только `pricing_ref`.
- Пороги классов не зашивать в скрипты: единственный источник — `routing.yaml`.
