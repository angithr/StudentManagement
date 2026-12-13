"""Student data model with validation."""
from dataclasses import dataclass


@dataclass
class Student:
    roll_no: int
    name: str
    course: str
    marks: float = 0.0

    def __post_init__(self):
        if not isinstance(self.roll_no, int) or self.roll_no <= 0:
            raise ValueError("roll_no must be a positive integer")
        if not self.name or not self.name.strip():
            raise ValueError("name cannot be empty")
        if not self.course or not self.course.strip():
            raise ValueError("course cannot be empty")
        if not 0 <= self.marks <= 100:
            raise ValueError("marks must be between 0 and 100")