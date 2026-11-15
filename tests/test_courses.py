"""US05 - course catalogue, creation and protected deletion."""

from __future__ import annotations

from db import execute, query

COURSE = {
    "code": "GL301",
    "title": "Agile Management Methods",
    "credits": "4",
    "teacher": "Dr. H. Ouaar",
    "semester": "S1",
}


def create_course(client, **overrides):
    data = dict(COURSE)
    data.update(overrides)
    return client.post("/courses/new", data=data, follow_redirects=True)


def test_catalogue_is_empty_at_start(client):
    response = client.get("/courses")
    assert response.status_code == 200
    assert b"The catalogue is empty" in response.data


def test_create_a_course(client):
    response = create_course(client)
    assert b"GL301" in response.data
    assert b"Agile Management Methods" in response.data


def test_course_code_is_normalised_to_upper_case(client):
    create_course(client, code="gl301")
    assert b"GL301" in client.get("/courses").data


def test_duplicate_course_code_is_rejected(client):
    create_course(client)
    response = create_course(client, title="Another course")
    assert b"already exists" in response.data
    assert client.get("/courses").data.count(b"GL301") >= 1
    assert b"Another course" not in client.get("/courses").data


def test_invalid_credit_count_is_rejected(client):
    response = create_course(client, credits="25")
    assert b"Credits must be between 1 and 10" in response.data


def test_delete_a_course_without_grades(client, app):
    create_course(client)
    with app.app_context():
        course_id = query("SELECT id FROM courses WHERE code = 'GL301'", one=True)["id"]
    client.post(f"/courses/{course_id}/delete", follow_redirects=True)
    assert b"The catalogue is empty" in client.get("/courses").data


def test_delete_is_refused_when_grades_exist(client, app):
    create_course(client)
    with app.app_context():
        execute(
            "INSERT INTO students (student_number, first_name, last_name, email) "
            "VALUES ('2026001', 'Amina', 'Benali', 'a@univ-biskra.dz')"
        )
        execute(
            "INSERT INTO grades (student_id, course_id, score, semester) "
            "SELECT s.id, c.id, 15, 'S1' FROM students AS s, courses AS c "
            "WHERE s.student_number = '2026001' AND c.code = 'GL301'"
        )
        course_id = query("SELECT id FROM courses WHERE code = 'GL301'", one=True)["id"]
    response = client.post(f"/courses/{course_id}/delete", follow_redirects=True)
    assert b"cannot be deleted" in response.data
    assert b"GL301" in client.get("/courses").data
