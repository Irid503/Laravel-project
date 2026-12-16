import sys
import timeit

# n бывает до 10^5, а стандартный лимит рекурсии около 1000
sys.setrecursionlimit(10 ** 5 + 1000)


def fact_it(n):
    """Факториал циклом."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fact_rec(n):
    """Факториал рекурсией."""
    if n <= 1:
        return 1
    return n * fact_rec(n - 1)


if __name__ == "__main__":
    n = 500
    print("Цикл:    ", timeit.timeit(lambda: fact_it(n), number=1000), "с")
    print("Рекурсия:", timeit.timeit(lambda: fact_rec(n), number=1000), "с")

# Вывод: при n = 500 и 1000 повторах цикл отработал примерно за 0.034 с,
# рекурсия - за 0.053 с. Цикл быстрее примерно в 1.5 раза: каждый рекурсивный
# вызов тратит время на создание кадра стека. Точные цифры зависят от компьютера.

# 1
