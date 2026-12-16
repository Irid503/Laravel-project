import sys


def main():
    total = sum(float(x) for x in sys.argv[1:])
    print(int(total) if total.is_integer() else total)


if __name__ == "__main__":
    main()

# 6
