def compute_average_scores(scores):
    """scores - кортежи оценок по предметам, на выходе средний балл каждого студента."""
    return tuple(sum(student) / len(student) for student in zip(*scores))


if __name__ == "__main__":
    n, x = map(int, input().split())  # студентов, предметов
    subjects = [tuple(map(float, input().split())) for _ in range(x)]
    for avg in compute_average_scores(subjects):
        print(f"{avg:.1f}")

# 11
