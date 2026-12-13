import unittest
from manager import StudentManager, StudentNotFoundError, DuplicateStudentError
from student import Student


class TestStudentManager(unittest.TestCase):
    def setUp(self):
        self.m = StudentManager()
        self.m.add(Student(1, "Anu", "MCA", 80))

    def test_add_and_get(self):
        self.assertEqual(self.m.get(1).name, "Anu")

    def test_duplicate_rejected(self):
        with self.assertRaises(DuplicateStudentError):
            self.m.add(Student(1, "Other", "MCA"))

    def test_missing_student(self):
        with self.assertRaises(StudentNotFoundError):
            self.m.get(99)

    def test_update_marks(self):
        self.m.update_marks(1, 90)
        self.assertEqual(self.m.get(1).marks, 90)

    def test_invalid_marks_rejected(self):
        with self.assertRaises(ValueError):
            self.m.update_marks(1, 150)

    def test_remove(self):
        self.m.remove(1)
        self.assertEqual(self.m.list_all(), [])

    def test_invalid_student(self):
        with self.assertRaises(ValueError):
            Student(-1, "X", "MCA")

    def test_search_by_name(self):
        self.m.add(Student(2, "Anand", "MCA", 70))
        names = [s.name for s in self.m.search_by_name("an")]
        self.assertEqual(names, ["Anu", "Anand"])


if __name__ == "__main__":
    unittest.main()

