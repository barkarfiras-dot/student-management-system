"""Dashboard: one page that summarises the whole system."""

from __future__ import annotations

from flask import Blueprint, render_template

from db import query

bp = Blueprint("dashboard", __name__)


@bp.get("/")
def index():
    stats = {
        "students": query("SELECT COUNT(*) AS n FROM students", one=True)["n"],
        "courses": query("SELECT COUNT(*) AS n FROM courses", one=True)["n"],
        "grades": query("SELECT COUNT(*) AS n FROM grades", one=True)["n"],
        "average": query("SELECT ROUND(AVG(score), 2) AS n FROM grades", one=True)["n"],
    }
    recent_students = query(
        """
        SELECT id, student_number, first_name, last_name, program
        FROM students
        ORDER BY id DESC
        LIMIT 5
        """
    )
    return render_template("index.html", stats=stats, recent_students=recent_students)
