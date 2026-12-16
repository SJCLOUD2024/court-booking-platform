from flask import Blueprint

from app.db import get_db

bp = Blueprint("courts", __name__)


@bp.get("/courts")
def list_courts():
    rows = get_db().execute("SELECT * FROM courts ORDER BY id").fetchall()
    return [dict(row) for row in rows]


@bp.get("/courts/<int:court_id>")
def get_court(court_id):
    row = get_db().execute("SELECT * FROM courts WHERE id = ?", (court_id,)).fetchone()
    if row is None:
        return {"error": "Court not found"}, 404
    return dict(row)
