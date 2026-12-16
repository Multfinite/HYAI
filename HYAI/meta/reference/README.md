---
id: meta.reference.readme
title: "HYAI/meta/reference/ — справочные снимки данных"
type: meta
status: review
authority: contract
visibility: internal
version: "1.0"
updated: "2026-12-04"
---

# `HYAI/meta/reference/`

Справочные снимки данных среды: списки и карты, устаревающие быстрее правил. Снимок
обновляется целиком по процедуре нормализации, а не правится точечно.

| Файл | Что | Обновление |
| --- | --- | --- |
| [`llm-models-canonical.yaml`](llm-models-canonical.yaml) | канонические имена LLM-моделей инвентаря: список, дата `updated`, провенанс | пересборка из свежего `opencode models` |
| [`llm-classification.md`](llm-classification.md) | классификация моделей по 10 осям (без стоимости): описания и источники | для каждой модели — значения и уровни `SPD`–`MMD` |
| [`llm-classification.yaml`](llm-classification.yaml) | классификация моделей по 10 осям (без стоимости): краткая карта | карта `model_id` → уровни осей `SPD`–`MMD` и `pricing_ref` |
| [`llm-pricing.yaml`](llm-pricing.yaml) | цены моделей за 1M токенов: вход/выход/кэш, класс стоимости | `python3 HYAI/tools/sync_model_data.py` |
| [`environment-quotas.md`](environment-quotas.md) | квоты, лимиты и ценовые окна сервисов среды | при изменении условий сервиса |

Правила:

1. У каждого снимка есть дата обновления (`updated`) и провенанс (`provenance`).
2. Снимок — референс для выбора модели (`HYAI-MOD-01`), а не источник истины: свежий
   инвентарь берётся из среды в момент задачи.
3. Обновление — полная пересборка файла теми же правилами нормализации.
