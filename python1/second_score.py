n = int(input())
scores = list(map(int, input().split()))[:n]

unique_scores = sorted(set(scores), reverse=True)
print(unique_scores[1])

# 7
