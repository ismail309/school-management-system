from tabulate import tabulate
from models.teacher import Teacher
from repositories.teacher_repository import TeacherRepository


class TeacherService:

    def __init__(self):
        self.repository = TeacherRepository()
        self.teachers = self.repository.load_Teachers()

    def add_teacher(self, teacher: Teacher) -> bool:
        if self.find_teacher(teacher.teacher_id):
            raise ValueError("teacher ID already exists")

        self.teachers.append(teacher)
        try:
            self.repository.save_Teachers(self.teachers)

        except Exception:
            self.teachers.remove(teacher)
            raise

        return True

    def teacher_exists(self, teacher_id: int) -> bool:
        return any(teacher.teacher_id == teacher_id for teacher in self.teachers)

    def find_teacher(self, teacher_id: int) -> Teacher | None:
        for teacher in self.teachers:
            if teacher.teacher_id == teacher_id:
                return teacher

        return None

    def update_teacher(self, teacher_id: int, **updated_fields) -> bool:

        teacher = self.find_teacher(teacher_id)

        if teacher is None:
            return False

        for field, value in updated_fields.items():

            if hasattr(teacher, field):
                setattr(teacher, field, value)

            else:
                raise AttributeError(f"Invalid field: {field}")

            # save changes to file
            try:
                self.repository.save_Teachers(self.teachers)

            except Exception:
                raise

        return True

    def delete_teacher(self, teacher_id: int) -> bool:
        is_deleted = False

        for i, teacher in enumerate(self.teachers):
            if teacher.teacher_id == teacher_id:
                del self.teachers[i]
                is_deleted = True
                break

        # save changes to file
        try:
            self.repository.save_Teachers(self.teachers)

        except Exception:
            raise

        return is_deleted

    def get_teacher(self, teacher_id: int) -> Teacher:
        for i, teacher in enumerate(self.teachers):
            if teacher.teacher_id == teacher_id:
                return self.teachers[i]

    def get_all_teachers(self):
        return self.teachers

    def get_teacher_status(self, teacher_id: int) -> str:
        for teacher in self.teachers:
            if teacher.teacher_id == teacher_id:
                status = str(teacher.status).lower()
                if status == "true":
                    return "Active"
                elif status == "false":
                    return "Inactive"
        return status

    # Display teachers information
    def display_teachers(self, teachers=None):

        if teachers is None:
            teachers = self.teachers

        if not teachers:
            print("No teachers to display. Choose option 1 to add a new teacher.")
            return

        table_data = []
        for teacher in teachers:
            table_data.append(
                [
                    str(teacher.teacher_id),
                    teacher.name,
                    teacher.father_name,
                    str(teacher.age),
                    teacher.gender,
                    teacher.email,
                    teacher.phone_number,
                    str(teacher.salary),
                    teacher.joining_date,
                    "Active" if teacher.status else "Inactive",
                ]
            )

        headers = [
            "Teacher Id",
            "Name",
            "Father Name",
            "Age",
            "Gender",
            "Email Address",
            "Phone Number",
            "Salary",
            "Joining Date",
            "Status",
        ]
        # print(tabulate(table_data, headers=headers, tablefmt="grid", missingval="—", ))
        print(
            tabulate(
                table_data,
                headers=headers,
                missingval="—",
            )
        )

    # search teachers
    def search_teachers(self, search_query: str) -> list[Teacher]:

        results = []

        for teacher in self.teachers:
            if (
                str(teacher.teacher_id) == search_query
                or search_query in teacher.name.lower()
            ):
                results.append(teacher)

        return results
