n = int(input())
arr = []

for _ in range(n):
    command, *params = input().split()
    params = list(map(int, params))

    if command == "insert":
        arr.insert(params[0], params[1])
    elif command == "append":
        arr.append(params[0])
    elif command == "remove":
        arr.remove(params[0])
    elif command == "pop":
        arr.pop()
    elif command == "sort":
        arr.sort()
    elif command == "reverse":
        arr.reverse()
    elif command == "print":
        print(arr)

# 9
