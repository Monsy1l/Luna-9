# Луна-9 · Первая мягкая посадка на Луну

**МАИ · ВАРКТ · М8О-111БВ-26**  
Команда Null Pointer Exception

Как меняются высота и скорость станции от начала торможения до касания поверхности? Мы моделируем этот участок полёта на Python и воспроизводим посадку в Kerbal Space Program (KSP).

## Навигатор

[Методика](#методика-сравнения) · [Команда](#команда) · [Материалы проекта](#материалы-проекта) · [Отчёт и презентация](https://github.com/Monsy1l/Luna-9/tree/main/docs)

[Задачи](https://github.com/Monsy1l/Luna-9/issues) · [Доска проекта](https://github.com/users/Monsy1l/projects/1) · [Формат CSV и правила работы](https://github.com/Monsy1l/Luna-9/blob/main/CONTRIBUTING.md) · [Изменения на проверке](https://github.com/Monsy1l/Luna-9/pulls)

### Рабочие разделы команды

Ссылки в таблице открывают рабочие ветки. Для просмотра общей версии используйте [материалы в main](#материалы-проекта).

| Участник и ветка | Задачи | Куда сохранять материалы |
| --- | --- | --- |
| Пётр · [physics](https://github.com/Monsy1l/Luna-9/tree/physics) | [№1 Модель](https://github.com/Monsy1l/Luna-9/issues/1) · [№5 Анализ и защита](https://github.com/Monsy1l/Luna-9/issues/5) | [Источники](https://github.com/Monsy1l/Luna-9/tree/physics/research) · [Уравнения](https://github.com/Monsy1l/Luna-9/tree/physics/math-model) · [Анализ](https://github.com/Monsy1l/Luna-9/tree/physics/analysis) · [Отчёт](https://github.com/Monsy1l/Luna-9/tree/physics/docs) |
| Дмитрий · [python](https://github.com/Monsy1l/Luna-9/tree/python) | [№2 Расчёт и телеметрия](https://github.com/Monsy1l/Luna-9/issues/2) | [Код](https://github.com/Monsy1l/Luna-9/tree/python/src) · [Расчётные CSV](https://github.com/Monsy1l/Luna-9/tree/python/data) · [Графики](https://github.com/Monsy1l/Luna-9/tree/python/plots) |
| Александр · [ksp-design](https://github.com/Monsy1l/Luna-9/tree/ksp-design) | [№3 Конструкция](https://github.com/Monsy1l/Luna-9/issues/3) | [Файлы .craft](https://github.com/Monsy1l/Luna-9/tree/ksp-design/ksp/crafts) · [Иллюстрации](https://github.com/Monsy1l/Luna-9/tree/ksp-design/screenshots) |
| Егор · [ksp-tests](https://github.com/Monsy1l/Luna-9/tree/ksp-tests) | [№4 Испытания](https://github.com/Monsy1l/Luna-9/issues/4) | [Сохранения](https://github.com/Monsy1l/Luna-9/tree/ksp-tests/ksp/saves) · [Телеметрия и протоколы](https://github.com/Monsy1l/Luna-9/tree/ksp-tests/data) · [Кадры полёта](https://github.com/Monsy1l/Luna-9/tree/ksp-tests/screenshots) |

### Как передать результат

1. Откройте задачу и переведите её в **In Progress**. Обновите свою ветку из main.
2. Перейдите в нужный каталог из таблицы, проверьте название ветки и сохраните изменения. В браузере для загрузки используйте **Add file → Upload files**.
3. Откройте [Pull Request](https://github.com/Monsy1l/Luna-9/compare) с базовой веткой main. Укажите номер задачи и способ проверки. Перенесите карточку в **In Review**.
4. После проверки и объединения изменений отметьте **Done**, если выполнены все пункты задачи.

**Пример передачи опыта.** Егор сохраняет в `data/run-001/` файлы `ksp.csv` и `README.md`. После их объединения с main Дмитрий обновляет ветку python, добавляет `model.csv` в тот же каталог и сохраняет графики в `plots/`. Пётр указывает номер опыта в анализе. Здесь run-001 — пример имени.

## Методика сравнения

1. По историческим источникам восстановить последовательность событий миссии «Луна-9». Для каждого численного значения указать источник и этап полёта.
2. Составить уравнения движения, описать допущения и решить задачу Коши численно.
3. Провести посадки на Муну в KSP. Для каждого опыта сохранить начальные условия, параметры аппарата и телеметрию.
4. Повторить условия каждого игрового опыта в расчёте. На общей шкале времени сравнить высоту, вертикальную скорость, длительность снижения и скорость касания.

Луна и Муна имеют разные параметры. Историческую миссию рассматриваем отдельно и сопоставляем только величины с одинаковым физическим смыслом. Для сравнения расчёта с KSP используем параметры игрового мира.

## Команда

| Участник | Зона ответственности | Ветка |
| --- | --- | --- |
| Пётр Смолков | Руководство, физико-математическая модель, анализ расхождений | `physics` |
| Дмитрий Козлаков | Численное решение, сбор телеметрии через kRPC, графики | `python` |
| Александр Мальцев | Конструкция аппарата в KSP и описание модели | `ksp-design` |
| Егор Морозов | Испытания в KSP, протоколы опытов и запись посадки | `ksp-tests` |

## Материалы проекта

| Этап | Каталоги |
| --- | --- |
| Исходные данные и уравнения | [Источники](https://github.com/Monsy1l/Luna-9/tree/main/research) · [Модель](https://github.com/Monsy1l/Luna-9/tree/main/math-model) |
| Расчёт и эксперимент | [Python](https://github.com/Monsy1l/Luna-9/tree/main/src) · [Конструкции](https://github.com/Monsy1l/Luna-9/tree/main/ksp/crafts) · [Сохранения](https://github.com/Monsy1l/Luna-9/tree/main/ksp/saves) |
| Обработка | [Данные](https://github.com/Monsy1l/Luna-9/tree/main/data) · [Графики](https://github.com/Monsy1l/Luna-9/tree/main/plots) · [Анализ](https://github.com/Monsy1l/Luna-9/tree/main/analysis) |
| Защита | [Иллюстрации](https://github.com/Monsy1l/Luna-9/tree/main/screenshots) · [Отчёт и презентация](https://github.com/Monsy1l/Luna-9/tree/main/docs) |

## Состояние работы

Проект на этапе подготовки. В [pyproject.toml](https://github.com/Monsy1l/Luna-9/blob/main/pyproject.toml) указан Python 3.12 или новее. Корневой [main.py](https://github.com/Monsy1l/Luna-9/blob/main/main.py) пока пуст. Код модели, результаты испытаний и выводы будут добавлены после проверки. Инструкции по запуску войдут в описание программной части.
