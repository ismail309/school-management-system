import json
import os
from models.student import Student


class StudentRepository:
    PATH = "data/students.json"

    def load_students(self) -> list[Student]:
        if not os.path.exists(self.PATH):
            with open(self.PATH, "w") as file:
                json.dump([], file)
        try:
            with open(self.PATH, "r") as file:
                data = json.load(file)
        except json.JSONDecodeError:
            return []

        students = []

        for item in data:
            student = Student.from_dict(item)
            students.append(student)

        return students

    def save_students(self, students: list[Student]) -> None:

        try:
            data = [student.to_dict() for student in students]

            with open(self.PATH, "w") as file:
                json.dump(data, file, indent=4)

        except PermissionError:
            raise PermissionError(f"Permission denied: Cannot write to {self.PATH}")

        except OSError as ex:
            raise OSError(f"Unable to save students data: {ex}")
