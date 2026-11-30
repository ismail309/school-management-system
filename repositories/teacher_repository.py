import json
import os
from models.teacher import Teacher


class TeacherRepository:
    PATH = "data/teachers.json"

    def load_Teachers(self) -> list[Teacher]:
        if not os.path.exists(self.PATH):
            with open(self.PATH, "w") as file:
                json.dump([], file)
        try:
            with open(self.PATH, "r") as file:
                data = json.load(file)
        except json.JSONDecodeError:
            return []

        teachers = []

        for item in data:
            teacher = Teacher.from_dict(item)
            teachers.append(teacher)

        return teachers

    def save_Teachers(self, Teachers: list[Teacher]) -> None:

        try:
            data = [teacher.to_dict() for teacher in Teachers]

            with open(self.PATH, "w") as file:
                json.dump(data, file, indent=4)

        except PermissionError:
            raise PermissionError(f"Permission denied: Cannot write to {self.PATH}")

        except OSError as ex:
            raise OSError(f"Unable to save Teachers data: {ex}")
