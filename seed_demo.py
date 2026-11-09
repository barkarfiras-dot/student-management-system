"""Fill the database with a small, realistic dataset for the Sprint demo.

Usage::

    python seed_demo.py
"""

from __future__ import annotations

from app import create_app
from db import execute, init_db, query

STUDENTS = [
    ("2026001", "Amina", "Benali", "amina.benali@univ-biskra.dz", "Software Engineering", 3),
    ("2026002", "Yacine", "Haddad", "yacine.haddad@univ-biskra.dz", "Software Engineering", 3),
    ("2026003", "Nour", "Mansouri", "nour.mansouri@univ-biskra.dz", "Information Systems", 2),
    ("2026004", "Karim", "Zerrouki", "karim.zerrouki@univ-biskra.dz", "Software Engineering", 4),
]

COURSES = [
    ("GL301", "Agile Management Methods", 4, "Dr. H. Ouaar", "S1"),
    ("GL302", "Software Architecture", 5, "Dr. S. Brahimi", "S1"),
    ("BD201", "Databases", 4, "Dr. M. Saadi", "S2"),
]

GRADES = [
    ("2026001", "GL301", 16.5, "S1"),
    ("2026001", "GL302", 14.0, "S1"),
    ("2026002", "GL301", 12.5, "S1"),
    ("2026003", "BD201", 17.0, "S2"),
    ("2026004", "GL302", 9.5, "S1"),
]


def main() -> None:
    app = create_app()
    with app.app_context():
        init_db()
        for table in ("grades", "courses", "students"):
            execute(f"DELETE FROM {table}")

        for student in STUDENTS:
            execute(
                """
                INSERT INTO students
                    (student_number, first_name, last_name, email, program, study_year)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                student,
            )
        for course in COURSES:
            execute(
                "INSERT INTO courses (code, title, credits, teacher, semester) VALUES (?, ?, ?, ?, ?)",
                course,
            )
        for number, code, score, semester in GRADES:
            student_id = query(
                "SELECT id FROM students WHERE student_number = ?", (number,), one=True
            )["id"]
            course_id = query("SELECT id FROM courses WHERE code = ?", (code,), one=True)["id"]
            execute(
                "INSERT INTO grades (student_id, course_id, score, semester) VALUES (?, ?, ?, ?)",
                (student_id, course_id, score, semester),
            )

        print(f"Demo data loaded: {len(STUDENTS)} students, {len(COURSES)} courses, {len(GRADES)} grades.")


if __name__ == "__main__":
    main()
