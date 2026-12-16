import math
import random


def circle_square_mk(r, n):
    """Площадь круга радиуса r методом Монте-Карло по n случайным точкам."""
    inside = 0
    for _ in range(n):
        x = random.uniform(-r, r)
        y = random.uniform(-r, r)
        if x * x + y * y <= r * r:
            inside += 1
    square_area = (2 * r) ** 2
    return square_area * inside / n


if __name__ == "__main__":
    r = 1
    exact = math.pi * r ** 2
    for n in (100, 1000, 10000, 100000, 1000000):
        approx = circle_square_mk(r, n)
        print(f"n={n:<7} площадь={approx:.4f} погрешность={abs(approx - exact):.4f}")

# Оценка погрешности (r = 1, точная площадь pi = 3.1416), средняя по нескольким запускам:
# n = 100 -> ~0.11, n = 1000 -> ~0.05, n = 10^4 -> ~0.01, n = 10^5 -> ~0.004, n = 10^6 -> ~0.002.
# Погрешность падает примерно как 1/sqrt(n): чтобы стать в 10 раз точнее,
# нужно в 100 раз больше точек. Результат случайный, цифры от запуска к запуску гуляют.

# 16
