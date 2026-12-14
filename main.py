


def avg_grade(grades: list[float]) -> float:

    if not grades:
        raise ValueError("Список оценок не должен быть пустым")
    return sum(grades) / len(grades)


def is_passed(avg: float) -> bool:

    return avg >= 4


if __name__ == "__main__":
    grades = [5, 4, 4, 3, 5]
    res = avg_grade(grades)
    print(f"[INFO] Средний балл по оценкам {grades}: {res:.2f}")
    passed = is_passed(res)
    print(f"Passed: {passed}")
