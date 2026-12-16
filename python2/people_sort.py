def person_lister(f):
    def inner(people):
        by_age = sorted(people, key=lambda p: int(p[2]))
        return [f(p) for p in by_age]
    return inner


@person_lister
def name_format(person):
    title = "Mr." if person[3] == "M" else "Ms."
    return f"{title} {person[0]} {person[1]}"


if __name__ == "__main__":
    people = [input().split() for _ in range(int(input()))]
    print(*name_format(people), sep="\n")

# 14
