def split_and_join(line):
    words = line.split(" ")
    return "-".join(words)


if __name__ == "__main__":
    print(split_and_join(input()))

# 11
