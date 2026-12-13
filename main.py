"""Command-line menu for the Student Management System."""
from manager import StudentManager, StudentNotFoundError, DuplicateStudentError
from student import Student

MENU = """
1. Add student
2. View all students
3. Update marks
4. Remove student
5. Exit
"""


def main() -> None:
    manager = StudentManager()
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                s = Student(int(input("Roll no: ")), input("Name: "),
                            input("Course: "), float(input("Marks: ")))
                manager.add(s)
                print("Added.")
            elif choice == "2":
                students = manager.list_all()
                if not students:
                    print("No students yet.")
                for s in students:
                    print(f"{s.roll_no:>4} | {s.name:<20} | {s.course:<10} | {s.marks}")
            elif choice == "3":
                manager.update_marks(int(input("Roll no: ")), float(input("New marks: ")))
                print("Updated.")
            elif choice == "4":
                manager.remove(int(input("Roll no: ")))
                print("Removed.")
            elif choice == "5":
                break
            else:
                print("Invalid choice.")
        except (ValueError, StudentNotFoundError, DuplicateStudentError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()