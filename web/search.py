"""US06 - Search for a student by number, name or e-mail."""

from __future__ import annotations

from flask import Blueprint, render_template, request

from db import query

bp = Blueprint("search", __name__, url_prefix="/search")

MIN_LENGTH = 2


@bp.get("")
def results():
    term = request.args.get("q", "").strip()
    students: list = []

    if len(term) >= MIN_LENGTH:
        pattern = f"%{term}%"
        students = query(
            """
            SELECT * FROM students
            WHERE student_number LIKE ?
               OR first_name     LIKE ?
               OR last_name      LIKE ?
               OR email          LIKE ?
               OR (first_name || ' ' || last_name)  LIKE ?
               OR (last_name  || ' ' || first_name) LIKE ?
            ORDER BY last_name COLLATE NOCASE, first_name COLLATE NOCASE
            """,
            (pattern,) * 6,
        )

    return render_template(
        "search/results.html",
        term=term,
        students=students,
        min_length=MIN_LENGTH,
        searched=len(term) >= MIN_LENGTH,
    )
