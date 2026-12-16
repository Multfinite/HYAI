---
id: report.kit.2026-12-16-task-taxonomy
title: "Таксономия задач L0–L4 и выбор модели по уровню"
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

# Таксономия задач L0–L4 и выбор модели по уровню

## Задача

Заменить булеву «тривиальность» полной таксономией: уровни задач `L0`–`L4` и типы задач внутри каждого уровня, чтобы классификатор возвращал `task_type` + `task_level`, а модель выбиралась по `allowed_cost_classes` уровня. Обновить `routing.yaml`, классификатор, навык классификации и плагин opencode.

## Что сделано

- `HYAI/meta/models/task-levels.yaml` — создан: уровни `L0`–`L4` (описание, допустимые классы стоимости, `review_required`, `guard_required`, `max_axes_needed`).
- `HYAI/meta/models/task-types.yaml` — создан: 22 типа задач с уровнем, описанием и сигналами.
- `HYAI/meta/models/routing.yaml` — добавлены класс `free` и секция `task_level_policy` (правила по уровням, `free_model_allowed_levels`, `notes`). Секции `trivial_task_policy` в репозитории не было — удалять было нечего.
- `HYAI/meta/models/README.md` — перечислены новые файлы.
- `HYAI/tools/classify_action.py` — `classify` заменён на `classify_task` (контракт → инструмент → дефолт `L2`); уровень типа читается из `task-types.yaml`, а не из зашитой таблицы (`3D`); `resolve_model_constraints(role, task_level, routing)` возвращает классы стоимости, fallback, оси, флаги ревью и `GUARD`; добавлены режимы `--classify-text` и `--pick-model`; вердикт `--hook` содержит `task_type`, `task_level`, `model_constraints`.
- `HYAI/core/agents/skills/task-classification/SKILL.md` — создан навык (уровни, типы, порядок классификации, правила, как агент узнаёт уровень). Навыка `trivial-task` в репозитории не было — переименовывать было нечего.
- `HYAI/core/agents/README.md` — навык добавлен в список.
- `HYAI/integrations/opencode/plugins/hyai-review.ts` — добавлены `chat.message` (классификация текста → `metadata.hyai_task_level`/`hyai_task_type`) и `chat.model` (модель по `allowed_cost_classes`); сообщение `ask` показывает уровень, тип и ограничения по модели.
- Проекции пересобраны: `build_agents.py --write` (26 агентов, 18 навыков).

## Проверка

- `classify_action.py --hook` на примерах: `read` → `inspect`/`L0`/`allow`; `rm -rf` → `irreversible`/`L4`/`deny` (нет политики безопасности проекта); правка `meta/policies/security.md` → `policy_change`/`L4`/`ask`; `--classify-text` «refactor the module and add tests» → `test_add`/`L1`, «read the file» → `inspect`/`L0`; `--pick-model` `L3/planner` → `minimax-m4` (`low`, дешевле прочих разрешённых).
- `python3 HYAI/tools/build_agents.py --write` → агентов 26; навыков 18.
- `frontmatter --check` → 386 файлов, проблем 0.
- `check_indexes` → 0; `check_links` → 0 битых (1449); `check_rules` → 463/0; `check_report` → 31/0; `whitespace` → 0; `check_model_coverage` → 499/500/499, проблем 0; `lint_terms` → 0; `assemble_agents --check` → актуален (203 строки); `check_domains` → 0; `check_manifest` → 0.

## Открытые вопросы

- Класс `free` объявлен, но ни одна модель его пока не имеет: цены заполнены только для 9 моделей снимка. До синхронизации уровень `L0` работает через `fallback_cost_class: very_low`. Нужно решение: `free` определяется нулевой ценой по прайсу или бесплатной квотой сервиса (в `llm-pricing.yaml` сведений о квотах нет).
- Хуки `chat.message` / `chat.model` написаны по спецификации, но наличие `chat.model` в этой версии opencode не проверено.
- `output.model` назначается только для id вида `provider/model`: сопоставление канонического имени модели с id в среде (каталог сессии) в плагине не решено.
- В `resolve_model_constraints` оси уровня ограничивают сверху требования роли (`min`): роль с более высоким порогом на `L0` получает уровень задачи, а не свой порог. Если это нежелательно, правило нужно поменять на `max`.
- Ранее отмеченное: значения осей из снимка (IQ 9, RSN 9, SAF 9) выходят за объявленные шкалы уровней; 491 модель без цены.
