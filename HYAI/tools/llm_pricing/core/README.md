---
id: hyai.tools.llm_pricing.core.readme
title: "llm_pricing/core — ядро инструментов"
type: reference
status: review
authority: none
visibility: internal
---

# `HYAI/tools/llm_pricing/core/`

Ядро нормализации, анализа и CLI-инфраструктуры.

## Документы

- `__init__.py` — пакет ядра.
- `schema.py` — нормализованная схема данных.
- `normalize.py` — нормализация источников.
- `fx.py` — USD-нормализация.
- `models_dev.py` — чтение models.dev каталога.
- `catalog.py` — компиляция каталога.
- `analyzer.py` — оценка стоимости по профилю использования.
- `cache.py` — кэш/промежуточные данные.
- `report.py` — отчёты.
- `opencode_auth.py` — экспорт opencode auth (в памяти, секреты не сохраняются).
