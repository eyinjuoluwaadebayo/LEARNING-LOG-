
import json


def save_students():
    data = []

    for student in students:
        data.append(
            {
                "name": student.name,
                "student_id": student.student_id,
                "grades": student.grades
            }
        )

    with open("gradebook.json", "w") as f:
        json.dump(data, f, indent=4)


class Student:
    def __init__(self, name, student_id, grades):
        self.name = name
        self.student_id = student_id
        self.grades = grades

    def calculate_average(self):
        if not self.grades:
            return 0

        total = sum(self.grades.values())
        return total / len(self.grades)


students = []


def get_valid_name():
    while True:
        name = input("Enter student name: ").strip()

        if not valid_name(name):
            print("Name cannot be empty.")
        else:
            return name


def check_student_id(student_id):
    for student in students:
        if student_id.lower() == student.student_id.lower():
            return False

    return True


def get_valid_student_id():
    while True:
        student_id = input("Enter student ID: ").strip()

        if not valid_student_id(student_id):
            print("Enter a valid ID.")
            continue

        if not check_student_id(student_id):
            print("Student ID already exists.")
            continue

        return student_id


def valid_name(name):
    try:
        return name.strip() != ""
    except AttributeError:
        return False


def valid_student_id(student_id):
    try:
        return student_id.strip() != ""
    except AttributeError:
        return False


def valid_grade(grade):
    if grade is True or grade is False:
        return False

    try:
        return 0 <= grade <= 100
    except TypeError:
        return False


def valid_grades(grades, required_subjects):
    try:
        for subject in required_subjects:
            if subject not in grades:
                return False

            if not valid_grade(grades[subject]):
                return False

        return True

    except (TypeError, AttributeError, KeyError):
        return False


def valid_student_records(data):
    return type(data) == list


def load_students():
    try:
        with open("gradebook.json", "r") as file:
            data = json.load(file)

        students.clear()

        if not valid_student_records(data):
            print("Warning: Student data must be a list.")
            return

        required_subjects = [
            "mathematics",
            "english",
            "physics",
            "chemistry",
            "biology"
        ]

        for student_data in data:

            try:
                name = student_data["name"]
                student_id = student_data["student_id"]
                grades = student_data["grades"]

            except (KeyError, TypeError):
                print("Warning: Incomplete student record skipped.")
                continue

            if not valid_name(name):
                print("Warning: Invalid student name skipped.")
                continue

            if not valid_student_id(student_id):
                print("Warning: Invalid student ID skipped.")
                continue

            if not check_student_id(student_id):
                print("Warning: Duplicate student ID skipped.")
                continue

            if not valid_grades(grades, required_subjects):
                print("Warning: Invalid or incomplete grades skipped.")
                continue

            student = Student(name, student_id, grades)
            students.append(student)

    except FileNotFoundError:
        students.clear()

    except json.JSONDecodeError:
        print("Warning: gradebook.json contains invalid data.")
        students.clear()


def get_valid_score(subject):
    while True:
        try:
            score = float(
                input(f"What did you get in {subject}? ")
            )

            if not valid_grade(score):
                print("Score must be between 0 and 100.")

            else:
                return score

        except ValueError:
            print("Please enter a valid number.")


def get_student_information():
    name = get_valid_name()
    student_id = get_valid_student_id()

    grades = {
        "mathematics": get_valid_score("Mathematics"),
        "english": get_valid_score("English"),
        "physics": get_valid_score("Physics"),
        "chemistry": get_valid_score("Chemistry"),
        "biology": get_valid_score("Biology")
    }

    student = Student(name, student_id, grades)

    students.append(student)

    save_students()

    print("Student registered successfully.")


def delete_a_student():
    student_id = input(
        "Enter the ID of the student you want to delete: "
    ).strip()

    for student in students:
        if student.student_id.lower() == student_id.lower():
            students.remove(student)
            save_students()

            print(
                f"Student with ID {student_id} has been deleted."
            )

            return

    print("Student not found.")


def view_student_average():
    student_name = input(
        "Enter the name of the student you want to view the average for: "
    ).strip()

    for student in students:
        if student.name.lower() == student_name.lower():

            average = student.calculate_average()

            print(f"Name: {student.name}")
            print(f"Average: {average:.2f}")

            return

    print("Student not found.")


def calculate_each_student_average():
    for student in students:

        average = student.calculate_average()

        print(f"Name: {student.name}")
        print(f"Average: {average:.2f}")
        print("-" * 20)


def search_for_a_student():
    student_name = input(
        "Enter the name of the student you want to search for: "
    ).strip()

    for student in students:
        if student.name.lower() == student_name.lower():

            print(f"Name: {student.name}")
            print(f"Student ID: {student.student_id}")

            grades = student.grades

            print(f"Mathematics: {grades['mathematics']}")
            print(f"English: {grades['english']}")
            print(f"Physics: {grades['physics']}")
            print(f"Chemistry: {grades['chemistry']}")
            print(f"Biology: {grades['biology']}")

            return

    print("Student not found.")


def view_all_students():
    if len(students) == 0:
        print("No students found.")
        return

    for student in students:

        print(f"Name: {student.name}")
        print(f"Student ID: {student.student_id}")

        grades = student.grades

        print(f"Mathematics: {grades['mathematics']}")
        print(f"English: {grades['english']}")
        print(f"Physics: {grades['physics']}")
        print(f"Chemistry: {grades['chemistry']}")
        print(f"Biology: {grades['biology']}")

        print("-" * 30)
