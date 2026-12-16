from flask import Blueprint

from app.db import get_db

bp = Blueprint("courts", __name__)


def find_court(court_id):
    """Return the court as a dict, or None if it does not exist."""
    row = get_db().execute("SELECT * FROM courts WHERE id = ?", (court_id,)).fetchone()
    return dict(row) if row else None


@bp.get("/courts")
def list_courts():
    rows = get_db().execute("SELECT * FROM courts ORDER BY id").fetchall()
    return [dict(row) for row in rows]


@bp.get("/courts/<int:court_id>")
def get_court(court_id):
    court = find_court(court_id)
    if court is None:
        return {"error": "Court not found"}, 404
    return court
