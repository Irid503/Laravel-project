n, m = map(int, input().split())
array = input().split()
liked = set(input().split())
disliked = set(input().split())

happiness = 0
for x in array:
    if x in liked:
        happiness += 1
    elif x in disliked:
        happiness -= 1

print(happiness)

# 18
