# Необходимо написать контекстные менеджеры cm_timer_1 и cm_timer_2, 
# которые считают время работы блока кода и выводят его на экран.
# После завершения блока кода в консоль должно вывестись time: 5.5 (реальное время может несколько отличаться).

# cm_timer_1 и cm_timer_2 реализуют одинаковую функциональность, но должны быть реализованы двумя различными способами:
# на основе класса;
# с использованием библиотеки contextlib.

from contextlib import contextmanager
from time import perf_counter, sleep


class cm_timer_1:
    def __enter__(self):
        self.started_at = perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"time: {perf_counter() - self.started_at:.6f}")


@contextmanager
def cm_timer_2():
    started_at = perf_counter()
    try:
        yield
    finally:
        print(f"time: {perf_counter() - started_at:.6f}")


if __name__ == "__main__":
    print("Таймер на основе класса")
    with cm_timer_1():
        sleep(0.1)

    print("Таймер на основе contextlib")
    with cm_timer_2():
        sleep(0.1)
