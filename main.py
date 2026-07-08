from manager import StudentManager
from utils import validate_email, validate_phone, validate_age
from colorama import Fore, Style, init

init(autoreset=True)


manager = StudentManager()

while True:

    print("\n" + "=" * 50)
    print("      STUDENT MANAGEMENT SYSTEM")
    print("=" * 50)

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Export CSV")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    # add student

    if choice == "1":

        name = input("Enter Name: ")

        age = input("Enter Age: ")

        if not validate_age(age):
            # print("❌ Invalid Age")
            print(Fore.RED + "❌ Invalid Age")
            continue

        course = input("Enter Course: ")

        city = input("Enter City: ")

        phone = input("Enter Phone Number: ")

        if not validate_phone(phone):
            # print("❌ Invalid Phone Number")
            print(Fore.RED + "❌ Invalid Phone Number")
            continue

        email = input("Enter Email: ")

        if not validate_email(email):
            # print("❌ Invalid Email")
            print(Fore.RED + "❌ Invalid Email")
            continue

        manager.add_student(
            name,
            int(age),
            course,
            city,
            phone,
            email
        )

# view student

    elif choice == "2":
        manager.view_students()

         # search student

    elif choice == "3":

        student_id = int(input("Enter Student ID: "))
        manager.search_student(student_id)

    # update

    elif choice == "4":

        student_id = int(input("Enter Student ID: "))
        manager.update_student(student_id)

    # delete

    elif choice == "5":

        student_id = int(input("Enter Student ID: "))
        manager.delete_student(student_id)

# export csv

    elif choice == "6":

        manager.export_csv()

    #  EXIT 

    elif choice == "7":

        print("\nThank You 😊")
        break

    else:
          print(Fore.YELLOW + "⚠ Invalid Choice")
        # print("\n❌ Invalid Choice")