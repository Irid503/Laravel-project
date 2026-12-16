VOWELS = "AEIOU"


def minion_game(word):
    kevin = 0
    stuart = 0
    length = len(word)

    # каждая подстрока, начинающаяся с позиции i, даёт 1 очко;
    # таких подстрок length - i
    for i, letter in enumerate(word):
        if letter in VOWELS:
            kevin += length - i
        else:
            stuart += length - i

    if kevin > stuart:
        return f"Кевин {kevin}"
    if stuart > kevin:
        return f"Стюарт {stuart}"
    return "Ничья"


if __name__ == "__main__":
    print(minion_game(input().strip()))

# 16
