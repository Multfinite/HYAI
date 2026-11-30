---
id: report.kit.2026-11-30-opencode-skills-run-checks-sync
title: "Проекции навыков OpenCode: HYAI-INT-31 и синхронная сборка обоих корней"
type: report
report_kind: task
domain: kit
profile: kit/domain-builder
status: approved
authority: none
visibility: internal
date: "2026-11-30"
workflow: task
decisions: [KIT-0010, KIT-0013]
---

# Проекции навыков OpenCode и соразмерные проверки

## Задача

Устранить причину, по которой агенты OpenCode безусловно запускали
`python3 HYAI/tools/run_checks.py`, и закрепить, чтобы дрейф не повторился. Предписание уже
принято как `KIT-0010` / `HYAI-INT-31` [И] `HYAI/meta/decisions/kit/KIT-0010-run-checks-scope.md`,
`HYAI/core/kernel/policies/interaction.md`, но `.opencode/skills/` не входил ни в сборку, ни в
проверку `build_skills.py`. Домен `kit`, профиль `kit/domain-builder`; готовность — оба корня
собираются и проверяются синхронно, полный конвейер зелёный.

## Что сделано

- `.opencode/skills/hyai-{cartography,docs,kit,narrative,picture,software,video}/SKILL.md` —
  единственное расхождение с актуальными проекциями `.claude/skills/` (строка «Перед завершением —
  `python3 HYAI/tools/run_checks.py`») заменено на ссылку на проверки по зоне правки (`HYAI-INT-31`).
- `HYAI/meta/manifest.yaml` — `skills.out` — список: `.claude/skills/` и `.opencode/skills/`;
  правка защищённой зоны по одобрению владельца 2026-11-30 [А].
- `HYAI/tools/build_skills.py` — сборка, проверка дрейфа, удаление устаревших и `--write` идут по
  всем корням из `skills.out`; ссылки считаются относительно каждого корня.
- `HYAI/tools/tests/test_skills.py` — тесты проверяют оба корня; добавлены проверки конфигурации
  двух корней и дрейфа именно в `.opencode/skills/`; URL-кодированные ссылки на агентов теперь
  проверяются по декодированному пути. Тесты не ослаблены.
- `HYAI/meta/decisions/kit/KIT-0013-skills-both-roots.md` — новое решение, индексы решений
  обновлены; `HYAI/tools/README.md` и `HYAI/core/shared/README.md` — документация двух корней.
- `HYAI/meta/reports/README.md` и `HYAI/meta/reports/kit/README.md` — отчёт добавлен в оба индекса.
- Источники норм не менялись: `HYAI/core/kernel/**` и `HYAI/core/shared/templates/skill-domain.md`
  уже содержали нужную формулировку [И].

## Проверка

| Проверка | Команда | Результат |
| --- | --- | --- |
| совпадение проекций | сравнение всех `SKILL.md` в `.claude/skills/` и `.opencode/skills/` | 71 / 71, расхождений 0 |
| сборка навыков | `python3 HYAI/tools/build_skills.py --check --json` | `roots: 2`, `drift: []`, `ok: true` |
| тесты навыков | `python3 -m unittest HYAI.tools.tests.test_skills -v` | 18 тестов, `OK` |
| индексы | `python3 HYAI/tools/check_indexes.py` | 0 падений |
| решения | `python3 HYAI/tools/check_decisions.py` | решений 0; несоответствий 0 |
| пробелы | `python3 HYAI/tools/whitespace.py <изменённые файлы>` | 0 замечаний |
| полный конвейер | `python3 HYAI/tools/run_checks.py` | 31 проверка, 0 падений |

До правки измерено [В]: 71 `SKILL.md` в каждом корне, расходились ровно 7 доменных навыков,
каждый diff сводился к одной строке. Первый полный прогон выявил одно падение: отчёт отсутствовал в
доменном индексе `HYAI/meta/reports/kit/README.md` (`HYAI-ART-09`); индекс исправлен,
`check_indexes.py` зелёный. Повторный полный конвейер: 31 проверка, 0 падений.

## Открытые вопросы

Статус `approved` отчёта и решения `KIT-0013` поставлен владельцем 2026-11-30 [А].

—
