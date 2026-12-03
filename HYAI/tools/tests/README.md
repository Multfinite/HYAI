---
id: hyai.tests.readme
title: "HYAI/tools/tests/ — тесты каркаса"
type: tool
status: approved
authority: contract
visibility: internal
version: "2.3"
updated: "2026-12-03"
---

# Тесты

Проверяют не продукт, а каркас: что движки действительно читают данные, что профили не пустые и что добавление домена не требует правок Python.

| Файл | Что покрывает |
| --- | --- |
| [`_kit.py`](_kit.py) | Копия каркаса во временный каталог и правки-мутации для тестов |
| [`test_core_tools.py`](test_core_tools.py) | `frontmatter`, `check_links`, `lint_terms`, `whitespace`, `check_indexes` на синтетических репозиториях |
| [`test_wait_ci.py`](test_wait_ci.py) | Аргументы, токен и разбор итога `HYAI/tools/wait_ci.py` без сети |
| [`test_domains.py`](test_domains.py) | Структура домена и профиля, контракт переопределений, зоны |
| [`test_reports_decisions.py`](test_reports_decisions.py) | Отчёты по доменам, виды отчётов, решения и `affects` |
| [`test_access.py`](test_access.py) | «Роль × призма», компетенции, карта понимания, выгрузки |
| [`test_rules.py`](test_rules.py) | Идентификаторы правил: формат, владелец, дубли, висячие ссылки, `retired`; ворота выгрузки |
| [`test_self_check.py`](test_self_check.py) | Матричный прогон по всем активным парам и сборка `AGENTS.md` |
| [`test_skills.py`](test_skills.py) | Навыки Agent Skills: формат имени и описания, дрейф, устаревшие, триггеры процедур, разрешимость ссылок; авторские навыки MCP — копия источника, запрет адресов, имён установок и внешних ссылок, ошибки источника |
| [`test_handoff_page.py`](test_handoff_page.py) | Сборщик страницы переноса `picture/handoff-page`: автономный HTML, ZIP, отказ на битом манифесте |
| [`test_eye_colour_contract.py`](test_eye_colour_contract.py) | Регрессия `PIC-QA-11`: ворота исходного цвета глаз в политиках и всех image-процессах picture |

Копия каркаса для мутаций — [`_kit.py`](_kit.py).

- [test_picture_cepi.py](test_picture_cepi.py) —29тестов структуры CEPI: маски, стадии, лимит, окружение, разрешение и доставка; без image API.

- [test_picture_ear_review.py](test_picture_ear_review.py) — 26 offline-тестов ear/1: scoped approval, геометрия, opacity provenance и граница маски.
