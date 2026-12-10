# Необходимо реализовать итератор Unique(данные), 
# который принимает на вход массив или генератор и итерируется по элементам, пропуская дубликаты.

# Правила работы:
# Итератор должен поддерживать работу как со списками, так и с генераторами.
# Итератор не должен модифицировать возвращаемые значения.
# U2 Строки в разном регистре считаются одинаковыми. Возвращается первый из встреченных вариантов (в исходном регистре).

class Unique:
    """Выдаёт первые вхождения элементов в исходном порядке."""

    def __init__(self, items, *, ignore_case=True):
        self.items = iter(items)
        self.ignore_case = ignore_case
        self.seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        for item in self.items:
            key = item
            if self.ignore_case and isinstance(item, str):
                key = item.casefold()
            if key not in self.seen:
                self.seen.add(key)
                return item
        raise StopIteration


if __name__ == "__main__":
    names = ["Иванов", "ИВАНОВ", "Орлова", "орлова"]
    print("U2:", list(Unique(names)))
    print("С учётом регистра:", list(Unique(names, ignore_case=False)))
    numbers = (number for number in [1, 2, 1, 3, 2])
    print("Числа из генератора:", list(Unique(numbers)))
