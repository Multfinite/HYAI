---
id: decision.kit.KIT-0016
title: "Ожидание процессов: подписка вместо фиксированного sleep"
type: decision
status: approved
authority: contract
visibility: internal
scope: kit
affects_domains: []
affects:
  - "HYAI/core/kernel/policies/interaction.md"
  - "HYAI/core/kernel/agents.md"
  - "HYAI/tools/wait_ci.py"
  - "HYAI/tools/README.md"
  - "AGENTS.md"
supersedes: null
---

# KIT-0016. Ожидание процессов: подписка вместо фиксированного sleep

## Решение

Долгое ожидание внешнего процесса (CI, сборка, длинный тест) оформляется подпиской
на завершение, а не фиксированным `sleep` на предполагаемую длительность. Если
среда даёт штатный watcher (`gh run watch`, событие MCP, callback), используется он.
Если штатного watcher'а нет, обязателен [`HYAI/tools/wait_ci.py`](../../../tools/wait_ci.py)
для GitHub Actions или эквивалентный условный опрос до смены состояния. Норма:
`HYAI-INT-32`.

## Почему

Фиксированный `sleep` не замечает раннее завершение, зря держит сессию, скрывает
провал и не даёт вовремя продолжить работу. Опрос с коротким интервалом завершается
в момент смены состояния и возвращает управление сразу.

## Границы

- Правило не отменяет ворота готовности `G0..G3` и проверку результата.
- Короткие технологические паузы (settle, backoff, ожидание готовности сервиса)
  не являются ожиданием внешнего процесса и под правило не попадают.
- Инструмент не заменяет штатный watcher: при его наличии используется watcher.

## Проверка

- `python3 HYAI/tools/wait_ci.py --repo <owner/name> <run-id>` завершается сразу
  после перехода run в `completed`.
- `python3 -m unittest HYAI/tools/tests/test_wait_ci.py`.
