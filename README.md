# Луна-9: первая мягкая посадка на Луну

**МАИ · ВАРКТ · М8О-111БВ-26**  
Команда Null Pointer Exception

Цель проекта — исследовать мягкую посадку станции «Луна-9», построить физико-математическую модель спуска и сравнить численный расчёт на Python с экспериментами в Kerbal Space Program (KSP) и историческими данными миссии.

## Материалы проекта

Общая версия проекта хранится в ветке `main`. Промежуточные материалы доступны в рабочих ветках.

| Раздел | Содержание |
| --- | --- |
| [Исторические данные](https://github.com/Monsy1l/Luna-9/tree/main/research) | Источники и параметры реальной миссии |
| [Физико-математическая модель](https://github.com/Monsy1l/Luna-9/tree/main/math-model) | Уравнения, начальные условия и допущения |
| [Программная часть](https://github.com/Monsy1l/Luna-9/tree/main/src) · [main.py](main.py) | Численное моделирование и сбор телеметрии через kRPC |
| [Конструкции KSP](https://github.com/Monsy1l/Luna-9/tree/main/ksp/crafts) · [Сохранения](https://github.com/Monsy1l/Luna-9/tree/main/ksp/saves) | Файлы аппарата и экспериментов |
| [Экспериментальные данные](https://github.com/Monsy1l/Luna-9/tree/main/data) · [Графики](https://github.com/Monsy1l/Luna-9/tree/main/plots) | Таблицы CSV и сопоставление результатов |
| [Анализ](https://github.com/Monsy1l/Luna-9/tree/main/analysis) | Расхождения, погрешности и выводы |
| [Иллюстрации](https://github.com/Monsy1l/Luna-9/tree/main/screenshots) · [Материалы защиты](https://github.com/Monsy1l/Luna-9/tree/main/docs) | Скриншоты, отчёт и презентация |

## Команда и рабочие ветки

| Участник | Ответственность | Куда загружать результаты |
| --- | --- | --- |
| **Пётр Смолков** — [physics](https://github.com/Monsy1l/Luna-9/tree/physics) | Тимлид, [модель](https://github.com/Monsy1l/Luna-9/issues/1), [анализ и защита](https://github.com/Monsy1l/Luna-9/issues/5) | [Источники](https://github.com/Monsy1l/Luna-9/tree/physics/research), [модель](https://github.com/Monsy1l/Luna-9/tree/physics/math-model), [анализ](https://github.com/Monsy1l/Luna-9/tree/physics/analysis), [отчёт](https://github.com/Monsy1l/Luna-9/tree/physics/docs) |
| **Дмитрий Козлаков** — [python](https://github.com/Monsy1l/Luna-9/tree/python) | [Численное решение, телеметрия и графики](https://github.com/Monsy1l/Luna-9/issues/2) | [Код](https://github.com/Monsy1l/Luna-9/tree/python/src), [данные](https://github.com/Monsy1l/Luna-9/tree/python/data), [графики](https://github.com/Monsy1l/Luna-9/tree/python/plots) |
| **Александр Мальцев** — [ksp-design](https://github.com/Monsy1l/Luna-9/tree/ksp-design) | [Конструкция аппарата в KSP](https://github.com/Monsy1l/Luna-9/issues/3) | [Файлы .craft](https://github.com/Monsy1l/Luna-9/tree/ksp-design/ksp/crafts), [иллюстрации](https://github.com/Monsy1l/Luna-9/tree/ksp-design/screenshots) |
| **Егор Морозов** — [ksp-tests](https://github.com/Monsy1l/Luna-9/tree/ksp-tests) | [Испытания аппарата и протоколы](https://github.com/Monsy1l/Luna-9/issues/4) | [Сохранения](https://github.com/Monsy1l/Luna-9/tree/ksp-tests/ksp/saves), [данные и протоколы](https://github.com/Monsy1l/Luna-9/tree/ksp-tests/data), [скриншоты](https://github.com/Monsy1l/Luna-9/tree/ksp-tests/screenshots) |

## Методика исследования

1. Восстановить параметры и этапы посадки «Луны-9» по историческим источникам.
2. Составить уравнения движения и решить их численно на Python.
3. Провести серию посадок на Муну в KSP с записью начальных условий и телеметрии.
4. Сравнить расчёт и симуляцию при одинаковых условиях по высоте, вертикальной скорости, времени снижения и скорости касания. Оценить различия с историческими данными с учётом физических различий Луны и Муны.

## Как загрузить свою работу

1. Откройте свою ветку по ссылке в таблице и обновите её из `main` перед началом работы.
2. Перейдите в нужную папку и нажмите **Add file → Upload files**. Укажите понятное сообщение коммита.
3. Откройте [Pull Request](https://github.com/Monsy1l/Luna-9/compare) в `main`, кратко опишите результат и способ его проверки. После проверки тимлидом изменения попадут в общую версию.

[Задачи проекта](https://github.com/Monsy1l/Luna-9/issues) · [Правила работы и формат телеметрии](CONTRIBUTING.md) · [История изменений](https://github.com/Monsy1l/Luna-9/commits/main/)
