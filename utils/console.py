def display_student_menu() -> None:
    print("1. Add a new student")
    print("2. View all students")
    print("3. Search students by ID or name")
    print("4. Update student information")
    print("5. Delete a Student")
    print("6. Check whether a student is active or inactive")
    print("7. Exit\n")


def prompt_until_valid(prompt, validator) -> str | int | bool | None:
    while True:
        try:
            value = input(prompt).strip()
            return validator(value)

        except ValueError as ex:
            print(ex)
