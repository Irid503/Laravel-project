import os
import re

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "example.txt")

with open(path, encoding="utf-8") as f:
    words = re.findall(r"\w+", f.read())

max_len = max(map(len, words))

# если самых длинных слов несколько - выводим все, без повторов, в порядке текста
seen = set()
for word in words:
    if len(word) == max_len and word not in seen:
        seen.add(word)
        print(word)

# 12
