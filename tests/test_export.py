"""US07 - grade report export to CSV (Sprint 3 candidate)."""

from __future__ import annotations

from tests.test_grades import add_grade, prepare


def test_csv_contains_the_grades(client, app):
    student_id, course_id = prepare(client, app)
    add_grade(client, student_id, course_id, "16.5")

    response = client.get(f"/grades/report.csv?student_id={student_id}")
    assert response.status_code == 200
    assert response.mimetype == "text/csv"
    assert "attachment; filename=\"grades-2026001.csv\"" in response.headers["Content-Disposition"]

    body = response.get_data(as_text=True)
    assert "Code,Title,Credits,Semester,Score,Result" in body
    assert "GL301,Agile Management Methods,4,S1,16.50,Pass" in body
    assert "Weighted average,16.50" in body
    assert "Credits earned,4" in body


def test_csv_of_a_student_without_grades_has_headers_only(client, app):
    student_id, _ = prepare(client, app)
    body = client.get(f"/grades/report.csv?student_id={student_id}").get_data(as_text=True)
    assert body.strip().endswith("Result")
    assert "Weighted average" not in body


def test_csv_without_a_student_redirects(client):
    response = client.get("/grades/report.csv", follow_redirects=True)
    assert b"Select a student before downloading" in response.data


def test_csv_of_an_unknown_student_redirects(client):
    response = client.get("/grades/report.csv?student_id=999", follow_redirects=True)
    assert b"This student does not exist" in response.data
