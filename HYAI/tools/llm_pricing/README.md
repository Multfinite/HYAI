---
id: hyai.tools.llm_pricing.readme
title: "llm_pricing — инструменты цен/квот LLM-провайдеров"
type: reference
status: review
authority: none
visibility: internal
version: "0.1"
updated: "2026-12-04"
---

# `HYAI/tools/llm_pricing/`

Инструменты v1 для извлечения каталога/квот LLM-провайдеров и оценки стоимости по профилю использования.

Контракт: `SW-0001`, спецификация `docs/specs/llm-pricing-tools-v1.md`.

## Статус

Реализован каркас v1: нормализованная схема, анализатор, опциональная USD-нормализация (additive),
адаптеры `opencode/commandcode/nanogpt` (public catalog scaffold + account snapshot stub),
CLI, fixture/contract тесты. Live HTTP/auth fetch помечен как `unknown/live_fetch_not_implemented_in_v1_scaffold`
там, где нет подтверждённого машинночитаемого endpoint; секреты не сохраняются и не логируются.

## Структура

```text
HYAI/tools/llm_pricing/
  __init__.py
  adapters/      # base.py, opencode.py, commandcode.py, nanogpt.py
  core/          # schema.py, normalize.py, fx.py, analyzer.py, cache.py, report.py
  tests/         # unittest + fixtures/
  cli.py
  catalog.v1.full.yaml
  __main__.py
```

## CLI

```bash
python -m HYAI.tools.llm_pricing catalog --provider opencode commandcode nanogpt --format yaml --output catalog.yaml
python -m HYAI.tools.llm_pricing catalog --provider opencode commandcode nanogpt --from-opencode-auth --format yaml
python -m HYAI.tools.llm_pricing estimate --provider opencode --model <id> --plan opencode-go   --input-tokens 100000 --output-tokens 20000 --format markdown
```

Опции: `--account-snapshot` (требует auth на вызов), `--api-key/--bearer-token`,
`--from-opencode-auth` (берёт credentials из `opencode auth export` только в памяти,
секреты не логируются/не сохраняются), `--prompt-auth` (скрытый ввод API key/token на провайдера),
`--usd-normalize --fx-rate EUR=1.08 --fx-source <name>` (USD только доп. поля).

## Проверки

```bash
python -m unittest discover -s HYAI/tools/llm_pricing/tests -p "test_*.py"
```
