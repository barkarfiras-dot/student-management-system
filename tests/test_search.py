"""US06 - student search."""

from __future__ import annotations

from tests.test_students import VALID, register


def test_short_query_is_not_executed(client):
    response = client.get("/search?q=a")
    assert response.status_code == 200
    assert b"Type at least 2 characters" in response.data


def test_search_by_partial_last_name(client):
    register(client)
    response = client.get("/search?q=benal")
    assert b"Benali Amina" in response.data
    assert b"1 result" in response.data


def test_search_by_student_number(client):
    register(client)
    response = client.get("/search?q=2026")
    assert b"2026001" in response.data


def test_search_by_email_domain(client):
    register(client)
    response = client.get("/search?q=@univ-biskra")
    assert b"Benali Amina" in response.data


def test_search_is_case_insensitive(client):
    register(client)
    response = client.get("/search?q=BENALI")
    assert b"Benali Amina" in response.data


def test_search_without_match(client):
    register(client)
    response = client.get("/search?q=zzz")
    assert b"No student matches" in response.data


def test_search_link_is_available_in_the_navigation(client):
    response = client.get("/")
    assert b'href="/search"' in response.data
