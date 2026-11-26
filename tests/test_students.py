"""US01 - student registration."""

from __future__ import annotations

VALID = {
    "student_number": "2026001",
    "first_name": "Amina",
    "last_name": "Benali",
    "email": "amina.benali@univ-biskra.dz",
    "program": "Software Engineering",
    "study_year": "3",
}


def register(client, **overrides):
    data = dict(VALID)
    data.update(overrides)
    return client.post("/students/new", data=data, follow_redirects=True)


def test_list_is_empty_at_start(client):
    response = client.get("/students")
    assert response.status_code == 200
    assert b"No student has been registered yet" in response.data


def test_register_a_student(client):
    response = register(client)
    assert response.status_code == 200
    assert b"Amina Benali" in response.data
    assert "2026001".encode() in response.data


def test_registered_student_has_a_detail_page(client):
    register(client)
    response = client.get("/students/1")
    assert response.status_code == 200
    assert b"amina.benali@univ-biskra.dz" in response.data


def test_duplicate_student_number_is_rejected(client):
    register(client)
    response = register(client, email="other@univ-biskra.dz")
    assert b"is already used" in response.data
    assert b"other@univ-biskra.dz" not in client.get("/students").data


def test_duplicate_email_is_rejected(client):
    register(client)
    response = register(client, student_number="2026002")
    assert b"already used by another student" in response.data
    assert "2026002".encode() not in client.get("/students").data


def test_required_fields_and_email_format_are_checked(client):
    response = register(client, first_name="", email="not-an-email")
    assert b"First name is required" in response.data
    assert b"E-mail address is not valid" in response.data


def test_study_year_must_be_between_1_and_5(client):
    response = register(client, study_year="9")
    assert b"Study year must be between 1 and 5" in response.data


def test_unknown_student_redirects_to_the_list(client):
    response = client.get("/students/42", follow_redirects=True)
    assert b"This student does not exist" in response.data


# --- US02: modify student information -----------------------------------


def test_edit_form_is_prefilled(client):
    register(client)
    response = client.get("/students/1/edit")
    assert response.status_code == 200
    assert b'value="Amina"' in response.data
    assert b'value="2026001"' in response.data


def test_modify_student_information(client):
    register(client)
    response = client.post(
        "/students/1/edit",
        data=dict(VALID, first_name="Amel", email="amel.benali@univ-biskra.dz"),
        follow_redirects=True,
    )
    assert b"updated" in response.data
    assert b"Amel" in response.data
    assert b"amel.benali@univ-biskra.dz" in response.data


def test_update_cannot_steal_another_students_number(client):
    register(client)
    register(
        client,
        student_number="2026002",
        email="yacine@univ-biskra.dz",
        first_name="Yacine",
        last_name="Haddad",
    )
    response = client.post(
        "/students/1/edit",
        data=dict(VALID, student_number="2026002"),
        follow_redirects=True,
    )
    assert b"is already used" in response.data
    assert b"2026001" in client.get("/students").data


def test_editing_an_unknown_student_redirects(client):
    response = client.get("/students/99/edit", follow_redirects=True)
    assert b"This student does not exist" in response.data
