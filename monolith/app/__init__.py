import os

from flask import Flask

from app import db
from app.courts import bp as courts_bp
from app.health import bp as health_bp


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.environ.get(
        "DATABASE_PATH", os.path.join(app.instance_path, "court_booking.db")
    )
    if config:
        app.config.update(config)

    os.makedirs(os.path.dirname(app.config["DATABASE"]), exist_ok=True)
    db.init_app(app)

    app.register_blueprint(health_bp)
    app.register_blueprint(courts_bp)
    return app
