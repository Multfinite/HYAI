---
id: decision.kit.KIT-0013
title: "Проекции навыков в обоих корнях: синхронная сборка и проверка"
type: decision
status: review
authority: contract
visibility: internal
scope: kit
affects_domains: []
affects:
  - "HYAI/meta/manifest.yaml"
  - "HYAI/tools/build_skills.py"
  - "HYAI/tools/tests/test_skills.py"
  - "HYAI/tools/README.md"
  - "HYAI/core/shared/README.md"
  - ".claude/skills/"
  - ".opencode/skills/"
supersedes: null
---

# KIT-0013. Проекции навыков в обоих корнях

## Решение

`skills.out` в манифесте — список корней `.claude/skills/` и `.opencode/skills/`.
`build_skills.py` собирает, проверяет и обновляет оба корня: дрейф или устаревший навык в любом
из них даёт `rc=1`, `--write` приводит оба к сборке. Выбор сделан владельцем 2026-11-30 [А];
статус `approved` ставит владелец (`HYAI-PERM-N05`).

## Почему

`KIT-0010` / `HYAI-INT-31` уже ограничивал полный конвейер, но `.opencode/skills/` не входил
ни в сборку, ни в проверку `build_skills.py`: семь доменных навыков там несли старую формулировку
и заставляли агентов OpenCode запускать `run_checks.py` безусловно [В]. Одноразовая синхронизация
не защищала от повтора.

## Границы

- Навык остаётся проекцией: источник — домен, профили и `AGENTS.md`; ручная правка сгенерированного
  `SKILL.md` перезаписывается сборкой (`KIT-0008`).
- Удаление устаревших навыков ограничено файлами с MARKER `build_skills.py`; навыки матрицы ролей
  из `build_agents.py` (`KIT-0011`) не трогаются.
- Тесты усилены, не ослаблены: добавлена проверка конфигурации обоих корней и дрейфа именно во
  втором корне; ссылки с URL-кодировкой теперь проверяются по декодированному пути.
- Полный `run_checks.py` остаётся обязательным при изменении манифеста, инструмента и навыков
  (`HYAI-INT-31`).

## Открытые вопросы

—
