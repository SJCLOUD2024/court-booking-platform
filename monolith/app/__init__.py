from flask import Flask

from app.health import bp as health_bp


def create_app(config=None):
    app = Flask(__name__)
    if config:
        app.config.update(config)

    app.register_blueprint(health_bp)
    return app
