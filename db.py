"""SQLite helpers shared by every blueprint.

The module follows the Flask "application factory" pattern: the connection is
opened lazily per request, stored on ``g`` and closed when the request ends.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

import click
from flask import current_app, g


def get_db() -> sqlite3.Connection:
    """Return the connection attached to the current application context."""
    if "db" not in g:
        g.db = sqlite3.connect(
            current_app.config["DATABASE"],
            detect_types=sqlite3.PARSE_DECLTYPES,
        )
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(exc: BaseException | None = None) -> None:
    """Close the connection at the end of the request."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def query(sql: str, args: tuple = (), one: bool = False):
    """Run a SELECT statement and return rows (or a single row)."""
    cursor = get_db().execute(sql, args)
    rows = cursor.fetchall()
    cursor.close()
    return (rows[0] if rows else None) if one else rows


def execute(sql: str, args: tuple = ()) -> int:
    """Run an INSERT/UPDATE/DELETE statement and return the new row id."""
    db = get_db()
    cursor = db.execute(sql, args)
    db.commit()
    last_id = cursor.lastrowid
    cursor.close()
    return last_id


def init_db() -> None:
    """Create the tables from ``schema.sql``."""
    db = get_db()
    with current_app.open_resource("schema.sql") as handle:
        db.executescript(handle.read().decode("utf-8"))
    db.commit()


@click.command("init-db")
def init_db_command() -> None:
    """Create the database tables (flask init-db)."""
    init_db()
    click.echo("Database initialised.")


def init_app(app) -> None:
    """Register database hooks and CLI commands on the application."""
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)


def database_exists(path: str) -> bool:
    """True when the SQLite file exists and is not empty."""
    file = Path(path)
    return file.exists() and file.stat().st_size > 0
