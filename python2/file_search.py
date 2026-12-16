import os
import sys


def find_file(name, start="."):
    """Ищет файл в папке и всех подпапках, возвращает путь или None."""
    for folder, _, files in os.walk(start):
        if name in files:
            return os.path.join(folder, name)
    return None


def first_lines(path, count=5):
    lines = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if len(lines) == count:
                break
            lines.append(line.rstrip("\n"))
    return lines


if __name__ == "__main__":
    filename = sys.argv[1]
    # ищем начиная с папки, где лежит сама программа
    here = os.path.dirname(os.path.abspath(__file__))
    found = find_file(filename, here)
    if found is None:
        print(f"Файл {filename} не найден")
    else:
        print("\n".join(first_lines(found)))

# 8
