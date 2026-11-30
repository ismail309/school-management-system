from models.student import Student
from services.student_service import StudentService
from validators.student_validator import *
from utils.utils import prompt_until_valid


def display_student_menu() -> None:

    student_service = StudentService()

    # default choice set to -1
    choice = -1
    while True:

        print("\n")
        print("---------------------------------------------")
        print("***            Manage Students            ***")
        print("---------------------------------------------")
        print("1. Add a new student")
        print("2. View all students")
        print("3. Search students by ID or name")
        print("4. Update student information")
        print("5. Delete a Student")
        print("6. Check whether a student is active or inactive")
        print("7. Back to main menu\n")

        try:
            choice = int(input("Enter Your Choice : "))
        except:
            print("Plese enter a valid number from above menu! ")
            choice = None
            continue

        # validate choice, it should be an interger
        if choice not in range(1, 8):
            print("Invalid choice, please enter number (1-7) from above menu. ")
        elif choice == 7:
            # print(f"Back to Main Menu")
            return
        elif choice == 1:
            print(f"Your choice is {choice}: Add New Student \n")
            student_id = prompt_until_valid(
                "Enter student ID (+ve Numbers Only): ", validate_student_id
            )

            while student_service.student_exists(student_id):
                print("Student ID already exists!")
                student_id = prompt_until_valid(
                    "Enter student ID (+ve Numbers Only): ", validate_student_id
                )

            name = prompt_until_valid("Enter student name: ", validate_name)
            father_name = prompt_until_valid(
                "Enter student father name: ", validate_father_name
            )
            age = prompt_until_valid("Enter Student Age: ", validate_age)
            gender = prompt_until_valid(
                "Enter student gender (Male or Female): ", validate_gender
            )
            email = prompt_until_valid("Enter student email address: ", validate_email)
            phone_number = prompt_until_valid(
                "Enter student phone number: ", validate_phone_number
            )
            student_class = prompt_until_valid(
                "Enter student class: ", validate_student_class
            )
            admission_date = prompt_until_valid(
                "Enter student admission date. Please use DD-MM-YYYY (e.g. 02-05-2001): ",
                validate_admission_date,
            )

            student = Student(
                student_id,
                name,
                father_name,
                age,
                gender,
                email,
                phone_number,
                student_class,
                admission_date,
            )

            is_added = student_service.add_student(student)
            if is_added:
                print("New student is added successfully.")
            else:
                print("Something went wrong while adding new student!")
            continue
        elif choice == 2:
            print(f"Your choice is {choice}: Display All Students")
            student_service.display_students()

            continue

        elif choice == 3:
            print(f"Your choice is {choice} Search Student")

            search_query = (
                input("Enter student ID or name to search student information :")
                .strip()
                .lower()
            )
            if not search_query:
                print(
                    "Student ID or student name required to search student information. \n"
                )

            search_result = student_service.search_students(search_query)
            if search_result:
                student_service.display_students(search_result)
            else:
                print(
                    "Student information not found against passed student id or name."
                )
            continue
        elif choice == 4:
            print(f"Your choice is {choice} Update Student")

            student_id = input(
                "Enter student ID (+ve Numbers Only) to update student information: "
            ).strip()
            student_id = validate_student_id(student_id)

            if not student_service.student_exists(student_id):
                print("Student record not found!")

            if student_id:

                name = prompt_until_valid("Enter student name: ", validate_name)

                father_name = prompt_until_valid(
                    "Enter student father name: ", validate_father_name
                )
                age = prompt_until_valid("Enter Student Age: ", validate_age)
                gender = prompt_until_valid(
                    "Enter student gender (Male or Female): ", validate_gender
                )
                email = prompt_until_valid(
                    "Enter student email address: ", validate_email
                )
                phone_number = prompt_until_valid(
                    "Enter student phone number: ", validate_phone_number
                )
                student_class = prompt_until_valid(
                    "Enter student class: ", validate_student_class
                )
                admission_date = prompt_until_valid(
                    "Enter student admission date. Please use DD-MM-YYYY (e.g. 02-05-2001): ",
                    validate_admission_date,
                )
                status = prompt_until_valid(
                    "Enter student status (Active or Inactive only.): ",
                    validate_student_status,
                )

                is_updated = student_service.update_student(
                    student_id,
                    name=name,
                    father_name=father_name,
                    age=age,
                    email=email,
                    phone_number=phone_number,
                    student_class=student_class,
                    admission_date=admission_date,
                    status=status,
                )
                if is_updated:
                    print("Student information updated successfully.")
                else:
                    print("Something went wrong. Unable to update student information.")
            continue
        elif choice == 5:
            print(f"Your choice is {choice} Delete Student")
            student_id = input("Enter student ID (+ve Numbers Only): ").strip()
            student_id = validate_student_id(student_id)

            if not student_service.student_exists(student_id):
                print("Student record not found!")

            if student_id:
                is_deleted = student_service.delete_student(student_id)
                if is_deleted:
                    print("Student record deleted successfully.")
                else:
                    print("Something went wrong! Unable to delete student record.")
            continue
        elif choice == 6:
            print(
                f"Your choice is {choice} Check whether a student is active or inactive"
            )
            student_id = input("Enter student ID (+ve Numbers Only): ").strip()
            student_id = validate_student_id(student_id)

            if not student_service.student_exists(student_id):
                print("Student record not found!")

            if student_id:
                status = student_service.get_student_status(student_id)
                print(f"Student status is {status}.")

            continue
