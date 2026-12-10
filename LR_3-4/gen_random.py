# Необходимо реализовать генератор gen_random(количество, минимум, максимум), который последовательно 
# выдаёт заданное количество случайных чисел в заданном диапазоне от минимума до максимума, включая границы диапазона.
# Тип генератора: G2	Нормальное распределение (random.gauss), значения округляются до целых 
# и не выходят за границы диапазона


from random import gauss


def gen_random(num_count, begin, end):
    """Генератор G2 с округлением и ограничением выборки границами."""
    if num_count < 0:
        raise ValueError("Количество чисел должно быть неотрицательным")
    if begin > end:
        raise ValueError("Минимум должен быть не больше максимума")

    mean = (begin + end) / 2
    sigma = (end - begin) / 6
    for _ in range(num_count):
        value = round(gauss(mean, sigma))
        yield max(begin, min(end, value))


if __name__ == "__main__":
    print("G2, 10 значений от 1 до 9:", list(gen_random(10, 1, 9)))
    print("Совпадающие границы:", list(gen_random(3, 5, 5)))
