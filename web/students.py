"""US01 - Register a student.

The page lists every registered student and provides the registration form.
"""

from __future__ import annotations

import re

from flask import Blueprint, flash, redirect, render_template, request, url_for

from db import execute, query

bp = Blueprint("students", __name__, url_prefix="/students")

PROGRAMS = (
    "Software Engineering",
    "Information Systems",
    "Computer Science",
)

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _read_form() -> dict:
    """Collect and normalise the values of the registration form."""
    return {
        "student_number": request.form.get("student_number", "").strip(),
        "first_name": request.form.get("first_name", "").strip(),
        "last_name": request.form.get("last_name", "").strip(),
        "email": request.form.get("email", "").strip().lower(),
        "program": request.form.get("program", PROGRAMS[0]).strip(),
        "study_year": request.form.get("study_year", "1").strip(),
    }


def _validate(form: dict, student_id: int | None = None) -> list[str]:
    """Return the list of validation errors for a submitted form.

    ``student_id`` is set when an existing record is edited, so that the
    record does not conflict with itself.
    """
    errors: list[str] = []

    if not form["student_number"]:
        errors.append("Student number is required.")
    if not form["first_name"]:
        errors.append("First name is required.")
    if not form["last_name"]:
        errors.append("Last name is required.")
    if not form["email"]:
        errors.append("E-mail is required.")
    elif not EMAIL_PATTERN.match(form["email"]):
        errors.append("E-mail address is not valid.")

    try:
        year = int(form["study_year"])
    except ValueError:
        errors.append("Study year must be a number between 1 and 5.")
    else:
        if not 1 <= year <= 5:
            errors.append("Study year must be between 1 and 5.")

    if form["program"] not in PROGRAMS:
        errors.append("Unknown program.")

    if form["student_number"]:
        duplicate = query(
            """
            SELECT id FROM students
            WHERE student_number = ? AND (? IS NULL OR id <> ?)
            """,
            (form["student_number"], student_id, student_id),
            one=True,
        )
        if duplicate:
            errors.append(f"Student number {form['student_number']} is already used.")

    if form["email"] and EMAIL_PATTERN.match(form["email"]):
        duplicate = query(
            "SELECT id FROM students WHERE email = ? AND (? IS NULL OR id <> ?)",
            (form["email"], student_id, student_id),
            one=True,
        )
        if duplicate:
            errors.append(f"The e-mail {form['email']} is already used by another student.")

    return errors


@bp.get("")
def index():
    students = query(
        "SELECT * FROM students ORDER BY last_name COLLATE NOCASE, first_name COLLATE NOCASE"
    )
    return render_template("students/list.html", students=students)


@bp.route("/new", methods=("GET", "POST"))
def create():
    if request.method == "POST":
        form = _read_form()
        errors = _validate(form)
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template(
                "students/form.html", student=form, programs=PROGRAMS, mode="create"
            )

        execute(
            """
            INSERT INTO students
                (student_number, first_name, last_name, email, program, study_year)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                form["student_number"],
                form["first_name"],
                form["last_name"],
                form["email"],
                form["program"],
                int(form["study_year"]),
            ),
        )
        flash(f"Student {form['first_name']} {form['last_name']} registered.", "success")
        return redirect(url_for("students.index"))

    return render_template(
        "students/form.html",
        student={"program": PROGRAMS[0], "study_year": "1"},
        programs=PROGRAMS,
        mode="create",
    )


@bp.get("/<int:student_id>")
def detail(student_id: int):
    student = query("SELECT * FROM students WHERE id = ?", (student_id,), one=True)
    if student is None:
        flash("This student does not exist.", "warning")
        return redirect(url_for("students.index"))
    return render_template("students/detail.html", student=student)


@bp.route("/<int:student_id>/edit", methods=("GET", "POST"))
def edit(student_id: int):
    student = query("SELECT * FROM students WHERE id = ?", (student_id,), one=True)
    if student is None:
        flash("This student does not exist.", "warning")
        return redirect(url_for("students.index"))

    if request.method == "POST":
        form = _read_form()
        errors = _validate(form, student_id)
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template(
                "students/form.html",
                student=form,
                programs=PROGRAMS,
                mode="edit",
                student_id=student_id,
            )

        execute(
            """
            UPDATE students
            SET student_number = ?, first_name = ?, last_name = ?,
                email = ?, program = ?, study_year = ?
            WHERE id = ?
            """,
            (
                form["student_number"],
                form["first_name"],
                form["last_name"],
                form["email"],
                form["program"],
                int(form["study_year"]),
                student_id,
            ),
        )
        flash(
            f"Student {form['first_name']} {form['last_name']} updated.",
            "success",
        )
        return redirect(url_for("students.detail", student_id=student_id))

    return render_template(
        "students/form.html",
        student=student,
        programs=PROGRAMS,
        mode="edit",
        student_id=student_id,
    )
