"""CRUD operations for students (in-memory)."""
from dataclasses import replace
from student import Student


class StudentNotFoundError(Exception):
    pass


class DuplicateStudentError(Exception):
    pass


class StudentManager:
    def __init__(self):
        self._students: dict[int, Student] = {}

    def add(self, student: Student) -> None:
        if student.roll_no in self._students:
            raise DuplicateStudentError(f"Roll no {student.roll_no} already exists")
        self._students[student.roll_no] = student

    def get(self, roll_no: int) -> Student:
        try:
            return self._students[roll_no]
        except KeyError:
            raise StudentNotFoundError(f"Roll no {roll_no} not found") from None

    def remove(self, roll_no: int) -> None:
        self.get(roll_no)  # raises if missing
        del self._students[roll_no]

    def update_marks(self, roll_no: int, marks: float) -> None:
        student = self.get(roll_no)
        # replace() re-runs validation in Student.__post_init__
        self._students[roll_no] = replace(student, marks=marks)

    def list_all(self) -> list[Student]:
        return sorted(self._students.values(), key=lambda s: s.roll_no)
        
    def search_by_name(self, text: str) -> list[Student]:
        text = text.strip().lower()
        return [s for s in self.list_all() if text in s.name.lower()]

    def average_marks(self) -> float:
        if not self._students:
            return 0.0
        return sum(s.marks for s in self._students.values()) / len(self._students)

    def topper(self) -> Student:
        if not self._students:
            raise StudentNotFoundError("No students available")
        return max(self._students.values(), key=lambda s: s.marks)
