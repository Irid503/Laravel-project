def fmt(x):
    """Целое число выводим без дробной части, остальное - до 2 знаков."""
    x = round(x, 2)
    return str(int(x)) if x == int(x) else f"{x:.2f}".rstrip("0")


capacity, n = map(float, input().split())

cargo = []
for _ in range(int(n)):
    name, weight, price = input().rsplit(maxsplit=2) 
    cargo.append((name, float(weight), float(price)))

cargo.sort(key=lambda item: item[2] / item[1], reverse=True)

taken = []
for name, weight, price in cargo:
    if capacity <= 0:
        break
    w = min(weight, capacity)
    taken.append((name, w, price * w / weight))
    capacity -= w

for name, w, p in sorted(taken, key=lambda item: item[2], reverse=True):
    print(name, fmt(w), fmt(p))

# 19
