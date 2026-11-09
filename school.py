import csv
import os
import tempfile


CSV_FILE = "school.csv"
ACCOUNT_FIELDS = ["username", "password", "role"]


def choose_role(action):
    while True:
        print(f"\n{action} as:")
        print("1. Student")
        print("2. Teacher")
        choice = input("Choose a role: ").strip().lower()
        if choice in ("1", "student"):
            return "student"
        if choice in ("2", "teacher"):
            return "teacher"
        print("Invalid choice. Please select 1 for Student or 2 for Teacher.")


def read_accounts():
    if not os.path.exists(CSV_FILE):
        return []

    with open(CSV_FILE, "r", newline="") as file:
        rows = list(csv.reader(file))

    if not rows:
        return []

    headers = [field.strip().lower() for field in rows[0]]
    if "username" in headers and "password" in headers:
        accounts = []
        for values in rows[1:]:
            row = dict(zip(headers, values))
            if "username" not in row or "password" not in row:
                raise ValueError("Invalid account data in school.csv.")
            accounts.append({
                "username": row["username"],
                "password": row["password"],
                "role": row.get("role") or "student",
            })
        return accounts

    # Older versions stored username and password without a header.
    return [
        {"username": row[0], "password": row[1], "role": "student"}
        for row in rows
        if len(row) >= 2
    ]


def write_accounts(accounts):
    directory = os.path.dirname(os.path.abspath(CSV_FILE))
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            "w", newline="", dir=directory, delete=False
        ) as file:
            temp_path = file.name
            writer = csv.DictWriter(file, fieldnames=ACCOUNT_FIELDS)
            writer.writeheader()
            writer.writerows(accounts)
        os.replace(temp_path, CSV_FILE)
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


def is_valid_password(password):
    return (
        len(password) >= 8
        and any(char.isalpha() for char in password)
        and any(char.isdigit() for char in password)
    )


def signup():
    role = choose_role("Sign up")

    while True:
        username = input("Enter a username: ").strip().title()
        password = input("Enter a password: ").strip()

        if not username or not password:
            print("Username and password cannot be empty.")
            continue

        if not is_valid_password(password):
            print("Password must be at least 8 characters long and contain both letters and numbers.")
            continue

        break

    accounts = read_accounts()
    accounts.append({"username": username, "password": password, "role": role})
    write_accounts(accounts)

    print("Account created successfully!")
    print("You can now log in with your credentials.")


def show_student_menu():
    while True:
        print("\nWelcome to the student dashboard!")
        print("1. Academic records")
        print("2. Course enrollment and registration")
        print("3. Timetable and class schedule")
        print("4. Payments and fees")
        print("5. Assignments, materials and submissions")
        print("6. Exit")

        try:
            option = int(input("Pick an option: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if option == 1:
            print("You have selected Academic records.")
            print("1. View grades")
            print("2. View transcripts")
            print("3. View attendance records")
        elif option == 2:
            print("You have selected Course enrollment and registration.")
            print("1. Enroll in a course")
            print("2. Drop a course")
            print("3. View enrolled courses")
        elif option == 3:
            print("You have selected Timetable and class schedule.")
            print("1. View timetable")
            print("2. View class schedule")
        elif option == 4:
            print("You have selected Payments and fees.")
            print("1. View payment history")
            print("2. Make a payment")
            print("3. View outstanding fees")
        elif option == 5:
            print("You have selected Assignments, materials and submissions.")
            print("1. View assignments")
            print("2. Submit assignments")
        elif option == 6:
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


def show_teacher_menu():
    while True:
        print("\nWelcome to the teacher dashboard!")
        print("1. Student academic records")
        print("2. Course management")
        print("3. Timetable and class schedule")
        print("4. Assignments and course materials")
        print("5. Exit")

        try:
            option = int(input("Pick an option: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if option == 1:
            print("You have selected Student academic records.")
            print("1. View student grades")
            print("2. Update student grades")
            print("3. View attendance records")
        elif option == 2:
            print("You have selected Course management.")
            print("1. View courses")
            print("2. Manage course enrollment")
        elif option == 3:
            print("You have selected Timetable and class schedule.")
            print("1. View timetable")
            print("2. Update class schedule")
        elif option == 4:
            print("You have selected Assignments and course materials.")
            print("1. Create assignments")
            print("2. Share course materials")
            print("3. Review submissions")
        elif option == 5:
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


def show_menu(role):
    if role == "teacher":
        show_teacher_menu()
    else:
        show_student_menu()


def login():
    role = choose_role("Log in")
    while True:
        username = input("Enter your username: ").strip().title()
        password = input("Enter your password: ").strip()

        if not username or not password:
            print("Username and password cannot be empty.")
            continue

        if not os.path.exists(CSV_FILE):
            print("No account file found. Please sign up first.")
            return

        for account in read_accounts():
            if (
                account["username"] == username
                and account["password"] == password
                and account["role"] == role
            ):
                print("Login successful!")
                show_menu(role)
                return

        print("Invalid username or password.")
        return


def main():
    while True:
        print("1. Sign up")
        print("2. Log in")
        print("3. Exit")

        try:
            choice = int(input("Choose an option: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if choice == 1:
            signup()
        elif choice == 2:
            login()
        elif choice == 3:
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
