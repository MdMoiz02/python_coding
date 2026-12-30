"""Demonstrate encapsulation with a student record."""

import math


class StudentRecord:
    def __init__(self, name: str) -> None:
        if not name.strip():
            raise ValueError("Student name cannot be empty.")

        self.__name = name.strip()
        self.__grades: list[float] = []

    @property
    def name(self) -> str:
        return self.__name

    @property
    def grades(self) -> tuple[float, ...]:
        return tuple(self.__grades)

    @property
    def average(self) -> float:
        if not self.__grades:
            return 0.0
        return sum(self.__grades) / len(self.__grades)

    def add_grade(self, grade: float) -> None:
        if not math.isfinite(grade) or not 0 <= grade <= 100:
            raise ValueError("Grade must be a number from 0 to 100.")
        self.__grades.append(grade)


def main() -> None:
    student = StudentRecord("Jordan")
    student.add_grade(88)
    student.add_grade(94)
    print(f"Student: {student.name}")
    print(f"Grades: {student.grades}")
    print(f"Average: {student.average:.1f}")


if __name__ == "__main__":
    main()
