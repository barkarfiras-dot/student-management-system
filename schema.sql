-- Student Management System - database schema
-- Every table is created with IF NOT EXISTS so the script can be replayed safely.

CREATE TABLE IF NOT EXISTS students (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    student_number TEXT    NOT NULL UNIQUE,
    first_name     TEXT    NOT NULL,
    last_name      TEXT    NOT NULL,
    email          TEXT    NOT NULL UNIQUE,
    program        TEXT    NOT NULL DEFAULT 'Software Engineering',
    study_year     INTEGER NOT NULL DEFAULT 1 CHECK (study_year BETWEEN 1 AND 5),
    created_at     TEXT    NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS courses (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    code      TEXT    NOT NULL UNIQUE,
    title     TEXT    NOT NULL,
    credits   INTEGER NOT NULL DEFAULT 3 CHECK (credits BETWEEN 1 AND 10),
    teacher   TEXT    NOT NULL,
    semester  TEXT    NOT NULL DEFAULT 'S1',
    created_at TEXT   NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS grades (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL REFERENCES students (id) ON DELETE CASCADE,
    course_id  INTEGER NOT NULL REFERENCES courses (id) ON DELETE RESTRICT,
    score      REAL    NOT NULL CHECK (score >= 0 AND score <= 20),
    semester   TEXT    NOT NULL DEFAULT 'S1',
    created_at TEXT    NOT NULL DEFAULT (datetime('now')),
    UNIQUE (student_id, course_id, semester)
);

CREATE INDEX IF NOT EXISTS idx_grades_student ON grades (student_id);
CREATE INDEX IF NOT EXISTS idx_grades_course  ON grades (course_id);
