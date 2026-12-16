n = int(input())

if n % 2 == 1:
    result = "Weird"
elif 2 <= n <= 5:
    result = "Not Weird"
elif 6 <= n <= 20:
    result = "Weird"
else:
    result = "Not Weird"

print(result)

# 2
