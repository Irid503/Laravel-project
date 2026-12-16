import csv
import os

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "products.csv")

totals = [0.0, 0.0, 0.0]  # взрослый, пенсионер, ребёнок

with open(path, encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)  # пропускаем заголовок
    for row in reader:
        for i in range(3):
            totals[i] += float(row[i + 1])

print(" ".join(f"{t:.2f}" for t in totals))

# 13
