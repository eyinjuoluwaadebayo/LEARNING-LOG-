from gradebook import (
    Student,
    get_valid_score
)
def test_get_valid_score(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "85")

    score = get_valid_score("mathematics")

    assert score == 85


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