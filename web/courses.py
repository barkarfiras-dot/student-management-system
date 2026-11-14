"""US05 - Manage courses: catalogue, creation and protected deletion."""

from __future__ import annotations

from flask import Blueprint, flash, redirect, render_template, request, url_for

from db import execute, query

bp = Blueprint("courses", __name__, url_prefix="/courses")

SEMESTERS = ("S1", "S2")


def _read_form() -> dict:
    return {
        "code": request.form.get("code", "").strip().upper(),
        "title": request.form.get("title", "").strip(),
        "credits": request.form.get("credits", "3").strip(),
        "teacher": request.form.get("teacher", "").strip(),
        "semester": request.form.get("semester", "S1").strip(),
    }


def _validate(form: dict) -> list[str]:
    errors: list[str] = []

    if not form["code"]:
        errors.append("Course code is required.")
    if not form["title"]:
        errors.append("Course title is required.")
    if not form["teacher"]:
        errors.append("Teacher name is required.")
    if form["semester"] not in SEMESTERS:
        errors.append("Semester must be S1 or S2.")

    try:
        credits = int(form["credits"])
    except ValueError:
        errors.append("Credits must be a number between 1 and 10.")
    else:
        if not 1 <= credits <= 10:
            errors.append("Credits must be between 1 and 10.")

    if form["code"]:
        duplicate = query("SELECT id FROM courses WHERE code = ?", (form["code"],), one=True)
        if duplicate:
            errors.append(f"Course code {form['code']} already exists.")

    return errors


@bp.get("")
def index():
    courses = query(
        """
        SELECT c.*, COUNT(g.id) AS grade_count
        FROM courses AS c
        LEFT JOIN grades AS g ON g.course_id = c.id
        GROUP BY c.id
        ORDER BY c.code
        """
    )
    return render_template("courses/list.html", courses=courses)


@bp.route("/new", methods=("GET", "POST"))
def create():
    if request.method == "POST":
        form = _read_form()
        errors = _validate(form)
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("courses/form.html", course=form, semesters=SEMESTERS)

        execute(
            """
            INSERT INTO courses (code, title, credits, teacher, semester)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                form["code"],
                form["title"],
                int(form["credits"]),
                form["teacher"],
                form["semester"],
            ),
        )
        flash(f"Course {form['code']} — {form['title']} added to the catalogue.", "success")
        return redirect(url_for("courses.index"))

    return render_template(
        "courses/form.html",
        course={"credits": "3", "semester": "S1"},
        semesters=SEMESTERS,
    )


@bp.post("/<int:course_id>/delete")
def delete(course_id: int):
    course = query("SELECT * FROM courses WHERE id = ?", (course_id,), one=True)
    if course is None:
        flash("This course does not exist.", "warning")
        return redirect(url_for("courses.index"))

    graded = query(
        "SELECT COUNT(*) AS n FROM grades WHERE course_id = ?", (course_id,), one=True
    )["n"]
    if graded:
        flash(
            f"{course['code']} cannot be deleted: {graded} grade(s) are already recorded "
            "for this course.",
            "error",
        )
        return redirect(url_for("courses.index"))

    execute("DELETE FROM courses WHERE id = ?", (course_id,))
    flash(f"Course {course['code']} deleted.", "success")
    return redirect(url_for("courses.index"))
