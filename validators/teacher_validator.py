from datetime import datetime


def validate_teacher_id(teacher_id: str) -> int:

    if not teacher_id:
        raise ValueError("teacher ID is required")

    if not teacher_id.isdigit():
        raise ValueError("You must enter a valid teacher ID (+ve Numbers Only)!")

    teacher_id = int(teacher_id)

    if teacher_id <= 0:
        raise ValueError("You must enter a valid teacher ID (+ve Numbers Only)!")

    return teacher_id


def validate_teacher_age(age: int):
    if not age or not age.isdigit():
        raise ValueError("Please enter valid teacher age!")
    age = float(age)
    if not (15 <= age <= 100):
        raise ValueError("Teacher age must be between 15 and 100.")

    return age


def validate_joining_date(joining_date: str) -> str:

    try:
        datetime.strptime(joining_date, "%d-%m-%Y")
        return joining_date

    except ValueError:
        raise ValueError("Invalid date. Please use DD-MM-YYYY (e.g. 02-05-2001).")


def validate_teacher_salary(salary: int):
    if not salary or not salary.isdigit():
        raise ValueError("Please enter valid teacher salary!")
    salary = int(salary)
    if salary <= 0:
        raise ValueError("Teacher salary must be above 0")

    return salary


def validate_teacher_status(status):
    status = str(status).lower()
    if status not in ("active", "inactive"):
        raise ValueError("Please enter valid teacher status (Active or Inactive).")

    if status == "active":
        return True
    else:
        return False
