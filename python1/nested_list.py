students = []
for _ in range(int(input())):
    name = input()
    score = float(input())
    students.append([name, score])

grades = sorted({score for _, score in students})
second_lowest = grades[1]

for name in sorted(name for name, score in students if score == second_lowest):
    print(name)

# 8
