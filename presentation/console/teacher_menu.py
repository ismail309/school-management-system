from models.teacher import Teacher
from services.teacher_service import TeacherService
from validators.person_validator import *
from validators.teacher_validator import *
from utils.utils import prompt_until_valid


def display_teacher_menu() -> None:

    teacher_service = TeacherService()

    # default choice set to -1
    choice = -1
    while True:

        print("\n")
        print("---------------------------------------------")
        print("***            Manage Teachers            ***")
        print("---------------------------------------------")
        print("1. Add a new teacher")
        print("2. View all teachers")
        print("3. Search teachers by ID or name")
        print("4. Update teacher information")
        print("5. Delete a teacher")
        print("6. Check whether a teacher is active or inactive")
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
            return
        elif choice == 1:
            print(f"Your choice is {choice}: Add New teacher \n")
            teacher_id = prompt_until_valid(
                "Enter teacher ID (+ve Numbers Only): ", validate_teacher_id
            )

            while teacher_service.teacher_exists(teacher_id):
                print("teacher ID already exists!")
                teacher_id = prompt_until_valid(
                    "Enter teacher ID (+ve Numbers Only): ", validate_teacher_id
                )

            name = prompt_until_valid("Enter teacher name: ", validate_name)
            father_name = prompt_until_valid(
                "Enter teacher father name: ", validate_father_name
            )
            age = prompt_until_valid("Enter teacher Age: ", validate_teacher_age)
            gender = prompt_until_valid(
                "Enter teacher gender (Male or Female): ", validate_gender
            )
            email = prompt_until_valid("Enter teacher email address: ", validate_email)
            phone_number = prompt_until_valid(
                "Enter teacher phone number: ", validate_phone_number
            )

            joining_date = prompt_until_valid(
                "Enter teacher joining date. Please use DD-MM-YYYY (e.g. 02-05-2001): ",
                validate_joining_date,
            )

            salary = prompt_until_valid(
                "Enter teacher salary: ", validate_teacher_salary
            )

            teacher = Teacher(
                teacher_id,
                name,
                father_name,
                age,
                gender,
                email,
                phone_number,
                joining_date,
                salary,
            )

            is_added = teacher_service.add_teacher(teacher)
            if is_added:
                print("New teacher is added successfully.")
            else:
                print("Something went wrong while adding new teacher!")
            continue
        elif choice == 2:
            print(f"Your choice is {choice}: Display All teachers")
            teacher_service.display_teachers()

            continue

        elif choice == 3:
            print(f"Your choice is {choice} Search teacher")

            search_query = (
                input("Enter teacher ID or name to search teacher information :")
                .strip()
                .lower()
            )
            if not search_query:
                print(
                    "teacher ID or teacher name required to search teacher information. \n"
                )

            search_result = teacher_service.search_teachers(search_query)
            if search_result:
                teacher_service.display_teachers(search_result)
            else:
                print(
                    "teacher information not found against passed teacher id or name."
                )
            continue
        elif choice == 4:
            print(f"Your choice is {choice} Update teacher")

            teacher_id = input(
                "Enter teacher ID (+ve Numbers Only) to update teacher information: "
            ).strip()
            teacher_id = validate_teacher_id(teacher_id)

            if not teacher_service.teacher_exists(teacher_id):
                print("teacher record not found!")

            if teacher_id:

                name = prompt_until_valid("Enter teacher name: ", validate_name)

                father_name = prompt_until_valid(
                    "Enter teacher father name: ", validate_father_name
                )
                age = prompt_until_valid("Enter teacher Age: ", validate_teacher_age)
                gender = prompt_until_valid(
                    "Enter teacher gender (Male or Female): ", validate_gender
                )
                email = prompt_until_valid(
                    "Enter teacher email address: ", validate_email
                )
                phone_number = prompt_until_valid(
                    "Enter teacher phone number: ", validate_phone_number
                )
                joining_date = prompt_until_valid(
                    "Enter teacher joining date. Please use DD-MM-YYYY (e.g. 02-05-2001): ",
                    validate_joining_date,
                )
                salary = prompt_until_valid(
                    "Enter teacher salary: ", validate_teacher_salary
                )
                status = prompt_until_valid(
                    "Enter teacher status (Active or Inactive only.): ",
                    validate_teacher_status,
                )

                is_updated = teacher_service.update_teacher(
                    teacher_id,
                    name=name,
                    father_name=father_name,
                    age=age,
                    email=email,
                    phone_number=phone_number,
                    joining_date=joining_date,
                    salary=salary,
                    status=status,
                )
                if is_updated:
                    print("Teacher information updated successfully.")
                else:
                    print("Something went wrong. Unable to update teacher information.")
            continue
        elif choice == 5:
            print(f"Your choice is {choice} Delete teacher")
            teacher_id = input("Enter teacher ID (+ve Numbers Only): ").strip()
            teacher_id = validate_teacher_id(teacher_id)

            if not teacher_service.teacher_exists(teacher_id):
                print("teacher record not found!")

            if teacher_id:
                is_deleted = teacher_service.delete_teacher(teacher_id)
                if is_deleted:
                    print("teacher record deleted successfully.")
                else:
                    print("Something went wrong! Unable to delete teacher record.")
            continue
        elif choice == 6:
            print(
                f"Your choice is {choice} Check whether a teacher is active or inactive"
            )
            teacher_id = input("Enter teacher ID (+ve Numbers Only): ").strip()
            teacher_id = validate_teacher_id(teacher_id)

            if not teacher_service.teacher_exists(teacher_id):
                print("teacher record not found!")

            if teacher_id:
                status = teacher_service.get_teacher_status(teacher_id)
                print(f"teacher status is {status}.")

            continue
