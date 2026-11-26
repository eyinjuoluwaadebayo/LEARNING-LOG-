

from gradebook import (
    search_for_a_student,
    delete_a_student,
    get_student_information,
    view_all_students,
    view_student_average,
    load_students
)




load_students()
while True:
    print("------------------------------")
    print("       GRADEBOOK SYSTEM")
    print("------------------------------")

    print("1. Register a student")
    print("2. View all students")
    print("3. Search for a student")
    print("4. View student average")
    print("5. Delete a student")
    print("6. Exit")

    option = input("Enter your choice: ").strip()

    try:
        if option == "1":
            student = get_student_information()
        elif option == "2":
            view_all_students()
        elif option == "3":
            search_for_a_student()
        elif option == "4":
            view_student_average()
        elif option == "5":
            delete_a_student()
        elif option == "6":
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")
    except ValueError as error:
        print(f"Error: {error}")