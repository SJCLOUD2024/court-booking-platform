from flask import Blueprint

from app.db import get_db

bp = Blueprint("courts", __name__)


@bp.get("/courts")
def list_courts():
    rows = get_db().execute("SELECT * FROM courts ORDER BY id").fetchall()
    return [dict(row) for row in rows]
