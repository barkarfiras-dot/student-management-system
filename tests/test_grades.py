"""US03 - grade entry, validation and filtering."""

from __future__ import annotations

from db import execute, query

STUDENT = {
    "student_number": "2026001",
    "first_name": "Amina",
    "last_name": "Benali",
    "email": "amina.benali@univ-biskra.dz",
    "program": "Software Engineering",
    "study_year": "3",
}
COURSE = {
    "code": "GL301",
    "title": "Agile Management Methods",
    "credits": "4",
    "teacher": "Dr. H. Ouaar",
    "semester": "S1",
}


def prepare(client, app):
    """Register one student and one course, return their ids."""
    client.post("/students/new", data=STUDENT, follow_redirects=True)
    client.post("/courses/new", data=COURSE, follow_redirects=True)

    with app.app_context():
        student_id = query("SELECT id FROM students", one=True)["id"]
        course_id = query("SELECT id FROM courses", one=True)["id"]
    return student_id, course_id


def add_grade(client, student_id, course_id, score="16", semester="S1"):
    return client.post(
        "/grades/new",
        data={
            "student_id": str(student_id),
            "course_id": str(course_id),
            "score": score,
            "semester": semester,
        },
        follow_redirects=True,
    )


def test_grades_page_is_empty_at_start(client):
    response = client.get("/grades")
    assert response.status_code == 200
    assert b"No grade recorded yet" in response.data


def test_record_a_grade(client, app):
    student_id, course_id = prepare(client, app)
    response = add_grade(client, student_id, course_id, "16,5")
    assert b"Grade recorded" in response.data
    assert b"16.50" in response.data
    assert b"Pass" in response.data


def test_failed_grade_is_flagged(client, app):
    student_id, course_id = prepare(client, app)
    response = add_grade(client, student_id, course_id, "8")
    assert b"Fail" in response.data


def test_score_out_of_range_is_rejected(client, app):
    student_id, course_id = prepare(client, app)
    response = add_grade(client, student_id, course_id, "25")
    assert b"between 0 and 20" in response.data
    assert b"No grade recorded yet" in client.get("/grades").data


def test_duplicate_grade_is_rejected(client, app):
    student_id, course_id = prepare(client, app)
    add_grade(client, student_id, course_id, "15")
    response = add_grade(client, student_id, course_id, "18")
    assert b"already exists for this student" in response.data
    assert b"15.00" in client.get("/grades").data
    assert b"18.00" not in client.get("/grades").data


def test_grade_can_be_filtered_by_course(client, app):
    student_id, course_id = prepare(client, app)
    client.post(
        "/courses/new",
        data={"code": "BD201", "title": "Databases", "credits": "4",
              "teacher": "Dr. M. Saadi", "semester": "S2"},
        follow_redirects=True,
    )
    with app.app_context():
        other_id = execute(
            "INSERT INTO courses (code, title, credits, teacher, semester) "
            "VALUES ('GL302', 'Architecture', 5, 'Dr. S. Brahimi', 'S1')"
        )
    add_grade(client, student_id, course_id, "14")
    response = client.get(f"/grades?course_id={course_id}")
    assert response.status_code == 200
    assert b"1 grade recorded" in response.data
    assert b"14.00" in response.data


# --- US04: grade report -------------------------------------------------


def test_report_asks_for_a_student(client):
    response = client.get("/grades/report")
    assert response.status_code == 200
    assert b"select a student" in response.data.lower()


def test_report_shows_weighted_average_and_credits(client, app):
    student_id, course_id = prepare(client, app)
    client.post(
        "/courses/new",
        data={"code": "GL302", "title": "Architecture", "credits": "5",
              "teacher": "Dr. S. Brahimi", "semester": "S1"},
        follow_redirects=True,
    )
    with app.app_context():
        other_id = query("SELECT id FROM courses WHERE code = 'GL302'", one=True)["id"]
    add_grade(client, student_id, course_id, "16")
    add_grade(client, student_id, other_id, "10")

    response = client.get(f"/grades/report?student_id={student_id}")
    assert response.status_code == 200
    # (16 * 4 + 10 * 5) / 9 = 12.67 ; all credits earned
    assert b"12.67" in response.data
    assert b"9" in response.data
    assert response.data.count(b"Pass") == 2


def test_report_of_a_student_without_grades(client, app):
    student_id, _ = prepare(client, app)
    response = client.get(f"/grades/report?student_id={student_id}")
    assert b"No grade has been recorded for this student" in response.data


def test_report_of_an_unknown_student(client):
    response = client.get("/grades/report?student_id=999", follow_redirects=True)
    assert b"This student does not exist" in response.data
