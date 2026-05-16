from flask import Flask

from .auth.routes import auth_bp
from .auth.session import load_logged_in_user
from .config import Config
from .db import init_db
from .main.routes import main_bp


def create_app():
    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config.from_object(Config)

    app.before_request(load_logged_in_user)
    # Blueprint дозволяє підключати маршрути групами:
    # main_bp для звичайних сторінок, auth_bp для реєстрації та логіну.
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)

    with app.app_context():
        init_db()

    return app
