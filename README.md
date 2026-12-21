# Луна-9 · Первая мягкая посадка на Луну

**Null Pointer Exception** · МАИ · М8О-111БВ-26 · ВАРКТ

Как меняются высота и скорость аппарата от начала торможения до касания поверхности? Мы сравниваем расчёт на Python с посадкой на Муну в Kerbal Space Program. Для каждого опыта задаём одинаковые начальные условия в модели и игре. Данные реальной «Луны-9» рассматриваем отдельно с учётом различий Луны и Муны.

**[Ракета v1.0](https://github.com/Monsy1l/Luna-9/blob/ksp-design/ksp/crafts/Luna9-Final-Mun-Mission-v1.0.craft)** · [Инструкция по сборке и испытаниям](https://github.com/Monsy1l/Luna-9/blob/ksp-design/ksp/crafts/Luna9-Final-Mun-Mission-v1.0.md) · [Проверка связи с KSP](https://github.com/Monsy1l/Luna-9/blob/main/main.py) · [Материалы защиты](https://github.com/Monsy1l/Luna-9/tree/main/docs)

## Где что лежит

| Раздел | Материалы в общей ветке `main` |
| --- | --- |
| Исследование | [Источники по миссии](https://github.com/Monsy1l/Luna-9/tree/main/research) · [Физико-математическая модель](https://github.com/Monsy1l/Luna-9/tree/main/math-model) |
| Программа и KSP | [Код Python](https://github.com/Monsy1l/Luna-9/tree/main/src) · [Конструкции](https://github.com/Monsy1l/Luna-9/tree/main/ksp/crafts) · [Сохранения](https://github.com/Monsy1l/Luna-9/tree/main/ksp/saves) |
| Эксперименты | [Протоколы и CSV](https://github.com/Monsy1l/Luna-9/tree/main/data) · [Графики](https://github.com/Monsy1l/Luna-9/tree/main/plots) · [Кадры полёта](https://github.com/Monsy1l/Luna-9/tree/main/screenshots) |
| Защита | [Анализ расхождений](https://github.com/Monsy1l/Luna-9/tree/main/analysis) · [Отчёт и презентация](https://github.com/Monsy1l/Luna-9/tree/main/docs) |

## Куда загружать файлы

Найдите свою строку и нажмите на тип файла. Откроется нужная папка **в вашей рабочей ветке**. Ссылка в среднем столбце ведёт к заданию.

| Участник и ветка | Задача | Папки для загрузки |
| --- | --- | --- |
| **Пётр Смолков**<br>[`physics`](https://github.com/Monsy1l/Luna-9/tree/physics) | Тимлид · [модель](https://github.com/Monsy1l/Luna-9/issues/1) и [анализ](https://github.com/Monsy1l/Luna-9/issues/5) | [Источники](https://github.com/Monsy1l/Luna-9/tree/physics/research) · [Уравнения](https://github.com/Monsy1l/Luna-9/tree/physics/math-model) · [Выводы](https://github.com/Monsy1l/Luna-9/tree/physics/analysis) · [Отчёт и презентация](https://github.com/Monsy1l/Luna-9/tree/physics/docs) |
| **Дмитрий Козлаков**<br>[`python`](https://github.com/Monsy1l/Luna-9/tree/python) | [Python и kRPC](https://github.com/Monsy1l/Luna-9/issues/2) | [Скрипты .py](https://github.com/Monsy1l/Luna-9/tree/python/src) · [Расчёт model.csv](https://github.com/Monsy1l/Luna-9/tree/python/data) · [Графики](https://github.com/Monsy1l/Luna-9/tree/python/plots) |
| **Александр Мальцев**<br>[`ksp-design`](https://github.com/Monsy1l/Luna-9/tree/ksp-design) | [Конструкция KSP](https://github.com/Monsy1l/Luna-9/issues/3) | [Ракета .craft и описание .md](https://github.com/Monsy1l/Luna-9/tree/ksp-design/ksp/crafts) · [Снимки сборки](https://github.com/Monsy1l/Luna-9/tree/ksp-design/screenshots) |
| **Егор Морозов**<br>[`ksp-tests`](https://github.com/Monsy1l/Luna-9/tree/ksp-tests) | [Испытания KSP](https://github.com/Monsy1l/Luna-9/issues/4) | [Сохранения .sfs](https://github.com/Monsy1l/Luna-9/tree/ksp-tests/ksp/saves) · [Телеметрия ksp.csv и протокол](https://github.com/Monsy1l/Luna-9/tree/ksp-tests/data) · [Кадры полёта](https://github.com/Monsy1l/Luna-9/tree/ksp-tests/screenshots) |

1. В выбранной папке проверьте ветку и нажмите **Add file → Upload files**. Перетащите файлы или папку опыта целиком.
2. Опишите изменение и нажмите **Commit changes**. Проверьте, что сохранили файлы в своей ветке.
3. Когда материал готов к проверке, [создайте Pull Request](https://github.com/Monsy1l/Luna-9/compare). Выберите `base: main` и свою ветку в `compare`. Укажите номер задачи и способ проверки.

**Один опыт — один номер.** Например, в `data/run-001/` Егор добавляет `ksp.csv` и протокол `README.md`. После объединения с `main` Дмитрий обновляет свою ветку и добавляет туда же `model.csv`. Пётр использует этот номер в анализе.

[Как запустить проверку и оформить опыт](https://github.com/Monsy1l/Luna-9/blob/main/CONTRIBUTING.md) · [Задачи команды](https://github.com/Monsy1l/Luna-9/issues) · [Изменения на проверке](https://github.com/Monsy1l/Luna-9/pulls)
