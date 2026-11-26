import mysql.connector
from add_student import Add_Student
from view_student import View_Student
from update_student import Update_Student
from delete_student import Delete_Student

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        Add_Student()

    elif choice == 2:
        View_Student()

    elif choice == 3:
        Update_Student()

    elif choice == 4:
        Delete_Student()

    elif choice == 5:
        print("Program closed.")
        break

    else:
        print("Invalid choice.")
