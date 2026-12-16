---
id: report.software.2026-12-08-n4d-vrm-handoff
title: "N4D Pro: переход от CGI-рендеров к пригодному VRM"
type: report
report_kind: task
domain: software
profile: software/code
status: review
authority: none
visibility: internal
date: "2026-12-08"
workflow: task
decisions: []
---

# N4D Pro: переход от CGI-рендеров к пригодному VRM

## Задача

После покупки Neural4D, перегенерации одежды и создания CGI-рендеров определить следующий шаг к 3D-аватару для VSeeFace, подготовить проверяемый маршрут и инструменты приёмки `.vrm`. Готовность измеряется наличием инвентаризованных файлов/папок, задокументированным маршрутом и работающим скриптом проверки; сам VRM появится только после ручной выгрузки из N4D.

## Что сделано

- `W:\assistant-stack\MODEL.md` — переписан на маршрут N4D Pro: различение рендеров и финального VRM, промпт тела/лица без одежды, шаг экспорта, приёмочные проверки и запасной путь.
- `W:\assistant-stack\N4D_VSEEFACE_WORKFLOW.md` — создан пошаговый процесс от генерации AnimeArt до открытия `.vrm` в VSeeFace и проверки lip-sync; анимации корпуса отделены от visemes.
- `W:\assistant-stack\scripts\inspect_vrm.py` — дополнен SHA-256 файла и списком embedded animations.
- `W:\assistant-stack\PLAN.md` — P3 обновлён: пользователь скачивает финальный `.vrm`, агент проверяет его и затем настраивает VSeeFace lip-sync.
- `W:\assistant-stack\assets\raw\`, `final\`, `audio_tests\` — созданы разделённые каталоги для исходников, принятой модели и аудио-тестов.
- `W:\assistant-stack\scripts\inspect_vrm.py` — добавлен детальный VRM 0.x-чекер: humanoid bones, expression clips, mapping для `A/I/U/E/O` и `Blink/Blink_L/Blink_R`.
- `HYAI/meta/reports/software/2026-12-08-n4d-vrm-handoff.md` — отчёт о переходе и текущих воротах.
- `HYAI/meta/reports/README.md` — отчёт добавлен в индекс.

Итоговый маршрут:

1. Выбрать самый чистый фронтальный CGI-рендер только как reference image для AnimeArt.
2. Не использовать generic Multi-View to 3D для финального аватара: этот путь даёт GLB/FBX/OBJ, а не native VRM AnimeArt.
3. В AnimeArt подтвердить финальную модель, встроенную проверку выражений и скачать `.vrm` в `W:\assistant-stack\assets\final\assistant.vrm`.
4. Запустить `check_vrm.py` и `inspect_vrm.py`.
5. Загрузить файл в VSeeFace и проверить audio lip-sync на TTS-образце.

## Проверка

| Проверка | Команда | Результат |
| --- | --- | --- |
| Синтаксис чекера | `python -m py_compile W:\assistant-stack\scripts\inspect_vrm.py` | пройдена |
| Smoke CLI | `python W:\assistant-stack\scripts\inspect_vrm.py W:\assistant-stack\assets\final\assistant.vrm` | `NOT_FOUND`, корректный отказ до появления файла |
| Поиск существующих экспортов | обход Downloads, Desktop, Documents, assistant-stack по `.vrm/.vrma/.glb/.fbx` | ни одного файла не найдено |
| Формат и липсинк-источник | официальная документация N4D AnimeArt и VSeeFace | подтверждены: N4D VRM 0.x/52 facial blendshape; VSeeFace нужен базовый набор `A/I/U/E/O` и blink |
| Индекс отчётов | `python HYAI/tools/check_report.py "HYAI\meta\reports\software\2026-12-08-n4d-vrm-handoff.md"` | 1 отчёт, 0 проблем |
| Формат промпта тела | `python HYAI/tools/whitespace.py "W:\assistant-stack\MODEL.md"` | 0 нарушений |
| Процесс и обновлённый чекер | `py_compile inspect_vrm.py`, `whitespace.py` новых файлов | пройдены |

## Открытые вопросы

- `Q-N4D-EXPORT-STATE` — пользователь не указал, есть ли уже скачанный `.vrm` в другой папке. Нужен путь к файлу или выгрузка в `assets\final`.
- `Q-N4D-FACE-MAP` — официальная страница заявляет 52 facial blendshape, но фактические имена VRM-клипов проверяются только на конкретном файле через `inspect_vrm.py`.
- `Q-VB-CABLE` — VB-Cable не установлен; для машинного голосового lip-sync через виртуальный микрофон нужна установка драйвера пользователем с правами администратора.
- `Q-N4D-LICENSE` — коммерческие права зафиксированы на странице AnimeArt; перед публичной продажей/выкладкой перечитать актуальный ToS.
