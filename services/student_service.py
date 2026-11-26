from tabulate import tabulate
from models.student import Student
from repositories.student_repository import StudentRepository


class StudentService:

    def __init__(self):
        self.repository = StudentRepository()
        self.students = self.repository.load_students()

    def add_student(self, student: Student) -> bool:
        if self.find_student(student.student_id):
            raise ValueError("Student ID already exists")

        self.students.append(student)
        try:
            self.repository.save_students(self.students)

        except Exception:
            self.students.remove(student)
            raise

        return True

    def student_exists(self, student_id: int) -> bool:
        return any(student.student_id == student_id for student in self.students)

    def find_student(self, student_id: int) -> Student | None:
        for student in self.students:
            if student.student_id == student_id:
                return student

        return None

    def update_student(self, student_id: int, **updated_fields) -> bool:

        student = self.find_student(student_id)

        if student is None:
            return False

        for field, value in updated_fields.items():

            if hasattr(student, field):
                setattr(student, field, value)

            else:
                raise AttributeError(f"Invalid field: {field}")

            # save changes to file
            try:
                self.repository.save_students(self.students)

            except Exception:
                raise

        return True

    def delete_student(self, student_id: int) -> bool:
        is_deleted = False

        for i, student in enumerate(self.students):
            if student.student_id == student_id:
                del self.students[i]
                is_deleted = True
                break

        # save changes to file
        try:
            self.repository.save_students(self.students)

        except Exception:
            raise

        return is_deleted

    def get_student(self, student_id: int) -> Student:
        for i, student in enumerate(self.students):
            if student.student_id == student_id:
                return self.students[i]

    def get_all_students(self):
        return self.students

    def get_student_status(self, student_id: int) -> str:
        for student in self.students:
            if student.student_id == student_id:
                status = str(student.status).lower()
                if status == "true":
                    return "Active"
                elif status == "false":
                    return "Inactive"
        return status

    # Display Students information
    def display_students(self, students=None):

        if students is None:
            students = self.students

        if not students:
            print("No students to display. Choose option 1 to add a new student.")
            return

        table_data = []
        for student in students:
            table_data.append(
                [
                    str(student.student_id),
                    student.name,
                    student.father_name,
                    str(student.age),
                    student.gender,
                    student.email,
                    student.phone_number,
                    student.student_class,
                    student.admission_date,
                    "Active" if student.status else "Inactive",
                ]
            )

        headers = [
            "Student Id",
            "Name",
            "Father Name",
            "Age",
            "Gender",
            "Email Address",
            "Phone Number",
            "Class",
            "Admission Date",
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

    # search students
    def search_students(self, search_query: str) -> list[Student]:

        results = []

        for student in self.students:
            if (
                str(student.student_id) == search_query
                or search_query in student.name.lower()
            ):
                results.append(student)

        return results
