import math


class Complex:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def __add__(self, other):
        return Complex(self.real + other.real, self.imaginary + other.imaginary)

    def __sub__(self, other):
        return Complex(self.real - other.real, self.imaginary - other.imaginary)

    def __mul__(self, other):
        return Complex(self.real * other.real - self.imaginary * other.imaginary,
                       self.real * other.imaginary + self.imaginary * other.real)

    def __truediv__(self, other):
        denom = other.real ** 2 + other.imaginary ** 2
        if denom == 0:
            raise ZeroDivisionError("деление на ноль")
        num = self * Complex(other.real, -other.imaginary)
        return Complex(num.real / denom, num.imaginary / denom)

    def mod(self):
        return Complex(math.hypot(self.real, self.imaginary), 0)

    def __str__(self):
        sign = "-" if self.imaginary < 0 else "+"
        return f"{self.real:.2f}{sign}{abs(self.imaginary):.2f}i"


if __name__ == "__main__":
    c = Complex(*map(float, input().split()))
    d = Complex(*map(float, input().split()))
    print(*[c + d, c - d, c * d, c / d, c.mod(), d.mod()], sep="\n")

# 15
