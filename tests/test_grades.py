"""US03 - grade entry, validation and filtering."""

from __future__ import annotations

from db import execute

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
    from db import query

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
