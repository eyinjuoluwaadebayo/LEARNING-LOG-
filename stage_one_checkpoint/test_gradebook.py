from gradebook import (
    Student,
    get_valid_score,
    get_valid_name,
    check_student_id,
    load_students,
    delete_a_student,
    save_students,
    students
)
def test_check_student_id():
    students.clear()

    student = Student("Samuel", "ST001", {})
    students.append(student)

    assert check_student_id("ST001") == False
    assert check_student_id("st001") == False
    assert check_student_id("ST002") == True

    students.clear()

def test_get_valid_score(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "85")

    score = get_valid_score("mathematics")

    assert score == 85


from gradebook import get_valid_name


def test_get_valid_name(monkeypatch):
    responses = iter(["", "   ", "Samuel"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(responses)
    )

    name = get_valid_name()

    assert name == "Samuel"

def test_student_creation():
    student = Student(
        "Samuel",
        "ST001",
        {
            "mathematics": 80,
            "english": 75,
            "physics": 90,
            "chemistry": 85,
            "biology": 70
        }
    )

    assert student.name == "Samuel"
    assert student.student_id == "ST001"
    assert student.grades["mathematics"] == 80
    assert student.grades["english"] == 75
    assert student.grades["physics"] == 90
    assert student.grades["chemistry"] == 85
    assert student.grades["biology"] == 70


def test_load_students_with_missing_key(tmp_path, monkeypatch):
    file = tmp_path / "gradebook.json"

    file.write_text(
        '[{"name": "Samuel", "grades": {}}]'
    )

    monkeypatch.chdir(tmp_path)

    load_students()

    assert students == []


def test_delete_student_by_id(monkeypatch):
    students.clear()

    students.extend([
        Student("Sam", "ST001", {}),
        Student("Sam", "ST002", {})
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "ST002"
    )

    monkeypatch.setattr(
        "gradebook.save_students",
        lambda: None
    )

    delete_a_student()

    assert len(students) == 1
    assert students[0].student_id == "ST001"

    students.clear()