"""US03 - Enter grades for a student and a course."""

from __future__ import annotations

import csv
import io

from flask import Blueprint, Response, flash, redirect, render_template, request, url_for

from db import execute, query

bp = Blueprint("grades", __name__, url_prefix="/grades")

SEMESTERS = ("S1", "S2")


def _students() -> list:
    return query(
        "SELECT id, student_number, first_name, last_name FROM students "
        "ORDER BY last_name COLLATE NOCASE, first_name COLLATE NOCASE"
    )


def _courses() -> list:
    return query("SELECT id, code, title FROM courses ORDER BY code")


def _read_form() -> dict:
    return {
        "student_id": request.form.get("student_id", "").strip(),
        "course_id": request.form.get("course_id", "").strip(),
        "score": request.form.get("score", "").strip().replace(",", "."),
        "semester": request.form.get("semester", "S1").strip(),
    }


def _validate(form: dict) -> list[str]:
    errors: list[str] = []

    if not form["student_id"]:
        errors.append("Please select a student.")
    elif query("SELECT id FROM students WHERE id = ?", (form["student_id"],), one=True) is None:
        errors.append("The selected student does not exist.")

    if not form["course_id"]:
        errors.append("Please select a course.")
    elif query("SELECT id FROM courses WHERE id = ?", (form["course_id"],), one=True) is None:
        errors.append("The selected course does not exist.")

    try:
        score = float(form["score"])
    except ValueError:
        errors.append("The score must be a number between 0 and 20.")
    else:
        if not 0 <= score <= 20:
            errors.append("The score must be between 0 and 20.")

    if form["semester"] not in SEMESTERS:
        errors.append("Semester must be S1 or S2.")

    if (
        form["student_id"].isdigit()
        and form["course_id"].isdigit()
        and form["semester"] in SEMESTERS
    ):
        duplicate = query(
            """
            SELECT id FROM grades
            WHERE student_id = ? AND course_id = ? AND semester = ?
            """,
            (int(form["student_id"]), int(form["course_id"]), form["semester"]),
            one=True,
        )
        if duplicate:
            errors.append(
                "A grade already exists for this student, this course and this semester."
            )

    return errors


def _render_form(form: dict):
    return render_template(
        "grades/form.html",
        grade=form,
        students=_students(),
        courses=_courses(),
        semesters=SEMESTERS,
    )


@bp.get("")
def index():
    course_id = request.args.get("course_id", "").strip()
    sql = """
        SELECT g.id, g.score, g.semester, g.created_at,
               s.id AS student_id, s.student_number,
               s.first_name, s.last_name,
               c.code AS course_code, c.title AS course_title, c.credits
        FROM grades AS g
        JOIN students AS s ON s.id = g.student_id
        JOIN courses  AS c ON c.id = g.course_id
    """
    args: tuple = ()
    if course_id.isdigit():
        sql += " WHERE g.course_id = ?"
        args = (course_id,)
    sql += " ORDER BY s.last_name COLLATE NOCASE, s.first_name, c.code"

    return render_template(
        "grades/list.html",
        grades=query(sql, args),
        courses=_courses(),
        selected_course=course_id,
    )


@bp.route("/new", methods=("GET", "POST"))
def create():
    if request.method == "POST":
        form = _read_form()
        errors = _validate(form)
        if errors:
            for error in errors:
                flash(error, "error")
            return _render_form(form)

        execute(
            "INSERT INTO grades (student_id, course_id, score, semester) VALUES (?, ?, ?, ?)",
            (
                int(form["student_id"]),
                int(form["course_id"]),
                float(form["score"]),
                form["semester"],
            ),
        )
        flash("Grade recorded.", "success")
        return redirect(url_for("grades.index"))

    return _render_form({"semester": "S1"})


@bp.get("/report")
def report():
    """US04 - full grade report of one student, with weighted average."""
    student_id = request.args.get("student_id", "").strip()
    students = _students()
    student = None
    rows: list = []
    summary = None

    if student_id.isdigit():
        student = query("SELECT * FROM students WHERE id = ?", (int(student_id),), one=True)
        if student is None:
            flash("This student does not exist.", "warning")
        else:
            rows = query(
                """
                SELECT g.score, g.semester, c.code, c.title, c.credits, c.teacher
                FROM grades AS g
                JOIN courses AS c ON c.id = g.course_id
                WHERE g.student_id = ?
                ORDER BY g.semester, c.code
                """,
                (student["id"],),
            )
            if rows:
                total_credits = sum(row["credits"] for row in rows)
                summary = {
                    "count": len(rows),
                    "credits": total_credits,
                    "earned": sum(row["credits"] for row in rows if row["score"] >= 10),
                    "average": round(
                        sum(row["score"] * row["credits"] for row in rows) / total_credits, 2
                    ),
                }

    return render_template(
        "grades/report.html",
        students=students,
        student=student,
        selected_student=student_id,
        rows=rows,
        summary=summary,
    )


@bp.get("/report.csv")
def report_csv():
    """US07 - export the grade report of one student as a CSV file."""
    student_id = request.args.get("student_id", "").strip()
    if not student_id.isdigit():
        flash("Select a student before downloading the report.", "warning")
        return redirect(url_for("grades.report"))

    student = query("SELECT * FROM students WHERE id = ?", (int(student_id),), one=True)
    if student is None:
        flash("This student does not exist.", "warning")
        return redirect(url_for("grades.report"))

    rows = query(
        """
        SELECT g.score, g.semester, c.code, c.title, c.credits
        FROM grades AS g
        JOIN courses AS c ON c.id = g.course_id
        WHERE g.student_id = ?
        ORDER BY g.semester, c.code
        """,
        (student["id"],),
    )

    buffer = io.StringIO()
    buffer.write("\ufeff")  # UTF-8 BOM so that Excel shows accents correctly
    writer = csv.writer(buffer)
    writer.writerow(["Code", "Title", "Credits", "Semester", "Score", "Result"])
    for row in rows:
        writer.writerow(
            [
                row["code"],
                row["title"],
                row["credits"],
                row["semester"],
                f"{row['score']:.2f}",
                "Pass" if row["score"] >= 10 else "Fail",
            ]
        )

    if rows:
        credits = sum(row["credits"] for row in rows)
        average = sum(row["score"] * row["credits"] for row in rows) / credits
        writer.writerow([])
        writer.writerow(["Weighted average", f"{average:.2f}"])
        writer.writerow(["Credits earned", sum(r["credits"] for r in rows if r["score"] >= 10)])

    filename = f"grades-{student['student_number']}.csv"
    return Response(
        buffer.getvalue(),
        mimetype="text/csv; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
