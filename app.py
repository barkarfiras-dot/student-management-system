"""Application factory of the Student Management System.

Features are added as Flask blueprints, one module per Product Backlog item,
so that each Git branch can be reviewed and merged independently.
"""

from __future__ import annotations

import os
from pathlib import Path

from flask import Flask

from db import database_exists, init_app as init_db_app, init_db
from web.dashboard import bp as dashboard_bp
from web.courses import bp as courses_bp
from web.grades import bp as grades_bp
from web.search import bp as search_bp
from web.students import bp as students_bp


def create_app(test_config: dict | None = None) -> Flask:
    """Build and configure the Flask application."""
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SMS_SECRET_KEY", "dev-secret-change-me"),
        DATABASE=str(Path(app.instance_path) / "sms.sqlite"),
    )

    if test_config is not None:
        app.config.update(test_config)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    init_db_app(app)

    if not database_exists(app.config["DATABASE"]):
        with app.app_context():
            init_db()

    # --- Feature blueprints (one per Product Backlog item) -----------------
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(students_bp)
    app.register_blueprint(courses_bp)
    app.register_blueprint(grades_bp)
    app.register_blueprint(search_bp)

    return app
