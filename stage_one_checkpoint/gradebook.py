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


students = []


def load_students():
    try:
        with open("gradebook.json", "r") as f:
            data = json.load(f)

        students.clear()

        for student_data in data:
            student = Student(
                student_data["name"],
                student_data["student_id"],
                student_data["grades"]
            )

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

            if score < 0 or score > 100:
                print(
                    "Score must be between 0 and 100."
                )

            else:
                return score

        except ValueError:
            print(
                "Please enter a valid number."
            )

def get_student_information():
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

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
    student_name = input(
        "Enter the name of the student you want to delete: "
    ).strip()

    for student in students:
        if student.name.lower() == student_name.lower():
            students.remove(student)
            save_students()

            print(
                f"Student {student_name} has been deleted."
            )

            return

    print("Student not found.")


def view_student_average():
    student_name = input(
        "Enter the name of the student you want to view the average for: "
    ).strip()

    for student in students:
        if student.name.lower() == student_name.lower():
            grades = student.grades

            total = sum(grades.values())
            average = total / len(grades)

            print(f"Name: {student.name}")
            print(f"Average: {average:.2f}")

            return

    print("Student not found.")


def calculate_each_student_average():
    for student in students:
        grades = student.grades

        total = sum(grades.values())
        average = total / len(grades)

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
            print(
                f"Student ID: {student.student_id}"
            )

            grades = student.grades

            print(
                f"Mathematics: {grades['mathematics']}"
            )

            print(
                f"English: {grades['english']}"
            )

            print(
                f"Physics: {grades['physics']}"
            )

            print(
                f"Chemistry: {grades['chemistry']}"
            )

            print(
                f"Biology: {grades['biology']}"
            )

            return

    print("Student not found.")


def view_all_students():
    if len(students) == 0:
        print("No students found.")
        return

    for student in students:
        print(f"Name: {student.name}")
        print(
            f"Student ID: {student.student_id}"
        )

        grades = student.grades

        print(
            f"Mathematics: {grades['mathematics']}"
        )

        print(
            f"English: {grades['english']}"
        )

        print(
            f"Physics: {grades['physics']}"
        )

        print(
            f"Chemistry: {grades['chemistry']}"
        )

        print(
            f"Biology: {grades['biology']}"
        )

        print("-" * 30)