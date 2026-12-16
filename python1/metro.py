n = int(input())
intervals = [tuple(map(int, input().split())) for _ in range(n)]
t = int(input())

count = sum(1 for start, end in intervals if start <= t <= end)
print(count)

# 15
