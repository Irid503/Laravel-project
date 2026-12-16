n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]
b = [list(map(int, input().split())) for _ in range(n)]

for i in range(n):
    row = []
    for j in range(n):
        row.append(sum(a[i][k] * b[k][j] for k in range(n)))
    print(*row)

# 20
