cube = lambda x: x ** 3


def fibonacci(n):
    nums = []
    a, b = 0, 1
    for _ in range(n):
        nums.append(a)
        a, b = b, a + b
    return nums


if __name__ == "__main__":
    n = int(input())
    print(list(map(cube, fibonacci(n))))

# 10
