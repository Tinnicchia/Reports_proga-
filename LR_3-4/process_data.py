# В предыдущих задачах были написаны все требуемые инструменты для работы с данными. Применим их на реальном примере.

# В файле data_light.json содержится фрагмент списка вакансий.

# Структура данных представляет собой список словарей с множеством полей: название работы, место, уровень зарплаты и т. д.

# Необходимо реализовать 4 функции — f1, f2, f3, f4. Каждая функция вызывается, принимая на вход результат работы предыдущей. 
# За счёт декоратора @print_result печатается результат, а контекстный менеджер cm_timer_1 выводит время работы цепочки функций.

# Предполагается, что функции f1, f2, f3 будут реализованы в одну строку. В реализации функциq f4 может быть до 3 строк.

# P2	по длине названия, затем по алфавиту	содержит подстроку «менеджер»	+ « (удалённо)»	100 000–200 000, кратно 5 000 (randrange)



import json
import sys
from pathlib import Path
from random import randrange

if __package__:
    from .cm_timer import cm_timer_1
    from .field import field
    from .print_result import print_result
    from .unique import Unique
else:
    from cm_timer import cm_timer_1
    from field import field
    from print_result import print_result
    from unique import Unique


@print_result
def f1(rows):
    return sorted(Unique(field(rows, "job-name")), key=lambda name: (len(name), name.casefold()))


@print_result
def f2(names):
    return list(filter(lambda name: "менеджер" in name.casefold(), names))


@print_result
def f3(names):
    return list(map(lambda name: name + " (удалённо)", names))


@print_result
def f4(names):
    salaries = (randrange(100_000, 200_001, 5_000) for _ in names)
    return [f"{name} — {salary} руб." for name, salary in zip(names, salaries)]


if __name__ == "__main__":
    path = Path(__file__).with_name("data_light.json")
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])

    with path.open(encoding="utf-8") as file:
        data = json.load(file)

    with cm_timer_1():
        names = f1(data)
        managers = f2(names)
        remote_jobs = f3(managers)
        f4(remote_jobs)
