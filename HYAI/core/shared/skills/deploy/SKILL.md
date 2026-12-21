---
name: deploy
description: "Развёртывание HYAI: установка плагина, агентов и скиллов в проект или глобально (~/.config/opencode), маркер .hyai-root и шаблон политики безопасности. Используй, когда просят «развернуть/установить HYAI», включить плагин ревью или обновить агентов в оболочке."
---

# Развёртывание HYAI

## Когда запускается
Пользователь просит «развернуть HYAI», «установить HYAI», «deploy HYAI» — в проект или глобально.

## Что должно быть применено

| Компонент | Проектный деплой | Глобальный деплой |
| --- | --- | --- |
| Плагин `hyai-review.ts` | `.opencode/plugins/hyai-review.ts` (копия) | `~/.config/opencode/plugins/hyai-review.ts` (симлинк на источник HYAI) |
| Агенты `HYAI-*.md` | `.opencode/agents/*.md` (рендер с локалью) | `~/.config/opencode/agents/*.md` (симлинк) |
| Скиллы | `.opencode/skills/*` (копия) | `~/.config/opencode/skills/*` (симлинк) |
| Политики | `./meta/policies/security.md` (шаблон из `HYAI/meta/policies/security.md`) | — |
| `opencode.json` | добавить `instructions` для скиллов, `permission` для опасных команд | аналогично |

## Порядок

1. Определите scope: `project` (по умолчанию) или `global`.
2. Определите локаль: `HYAI_LOCALE` (env) или язык пользователя (по умолчанию `en`).
3. Запустите:
   ```bash
   python3 HYAI/tools/deploy.py --scope <project|global> --locale <en|ru|...>
   ```
4. Проверьте:
   - проект: `ls .opencode/plugins/ .opencode/agents/`
   - глобально: `ls -la ~/.config/opencode/plugins/ ~/.config/opencode/agents/ | grep HYAI`
5. Для глобального деплоя убедитесь, что `HYAI_ROOT` доступен плагину:
   - либо через env `HYAI_ROOT=/path/to/HYAI` в шелле, где запускается opencode;
   - либо через маркер-файл `.hyai-root` в проекте;
   - либо HYAI установлен как сабмодуль в `./HYAI`.

## Глобальные роли HYAI через junction

При глобальном деплое каталог `~/.config/opencode/agents/` может содержать подкаталог (junction) `HYAI`, указывающий на `<HYAI_ROOT>/.opencode/agents`. В этом случае агенты получают префикс `HYAI/` и доступны под именами:

- `HYAI/Coordinator/General`
- `HYAI/Planner/General`
- `HYAI/Auditor/General`
- `HYAI/Seeker/General`
- `HYAI/Coordinator/Department`
- `HYAI/Planner/Department`
- `HYAI/Head/Department`
- `HYAI/Executor/Executor`
- `HYAI/Reviewer/Executor`
- `HYAI/Fixer/Executor`
- `HYAI/Auditor/Department`
- `HYAI/Seeker/Department`
- `HYAI/Principles Reviewer/Executor`

Путь junction: `~/.config/opencode/agents/HYAI -> <HYAI_ROOT>/.opencode/agents`.

**Внимание:** при открытии самого репозитория HYAI как проекта его `.opencode/agents` даёт те же роли без префикса (`Planner/Department`), что приводит к дублированию. Чтобы избежать дублей, либо удалите junction `~/.config/opencode/agents/HYAI`, либо не открывайте корень HYAI как проект.

## GUARD
Перед деплоем **спросите пользователя**:
- scope (project / global);
- локаль (язык имён ролей);
- подтвердить запись в `~/.config/opencode/` (если global).

## Что НЕ делает деплой
- Не перезаписывает существующие агенты пользователя (кроме сгенерированных HYAI).
- Не меняет `opencode.json` без явного подтверждения (только предлагает diff).
- Не трогает `permission`, если пользователь не согласился.
