def wrapper(f):
    def fun(numbers):
        formatted = []
        for num in numbers:
            digits = num[-10:]
            formatted.append(
                f"+7 ({digits[:3]}) {digits[3:6]}-{digits[6:8]}-{digits[8:]}")
        return f(formatted)
    return fun


@wrapper
def sort_phone(numbers):
    return sorted(numbers)


if __name__ == "__main__":
    n = int(input())
    phones = [input() for _ in range(n)]
    print(*sort_phone(phones), sep="\n")

# 13
