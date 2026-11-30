from presentation.console.student_menu import display_student_menu
from presentation.console.teacher_menu import display_teacher_menu

# default choice set to -1
choice = -1
while True:

    print("---------------------------------------------")
    print("***       Student Management System       ***")
    print("---------------------------------------------")

    print("1. Manage Students")
    print("2. Manage Teachers")
    print("3. Exit\n")

    try:
        choice = int(input("Enter Your Choice : "))
    except:
        print("Plese enter a valid number from above menu! ")
        choice = None
        continue

    # validate choice, it should be an interger
    if choice not in range(1, 4):
        print("Invalid choice, please enter number (1-3) from above menu. ")
    elif choice == 3:
        print(f"You Chose 3 to Exit! Good Bye. See You Soon!")
        break
    elif choice == 1:
        print(f"Your choice is {choice}: Manage Student \n")
        display_student_menu()
        continue
    elif choice == 2:
        print(f"Your choice is {choice}: Manage Teachers \n")
        display_teacher_menu()
        continue
    print("\n")
