import os

from dotenv import load_dotenv
from flask import Flask

from .errors import register_error_handlers
from .legacy_migrate import migrate_legacy_sqlite
from .models import db
from .routes.auth import register_auth_routes
from .routes.quiz import register_quiz_routes
from .services.ai_grader import AIGrader


load_dotenv()


def _normalize_database_url(database_url: str) -> str:
    if database_url.startswith("postgres://"):
        database_url = "postgresql://" + database_url[len("postgres://"):]
    if database_url.startswith("postgresql://"):
        database_url = "postgresql+psycopg://" + database_url[len("postgresql://"):]
    return database_url


def _database_uri(app: Flask) -> str:
    database_url = (os.getenv("DATABASE_URL") or "").strip()
    if database_url:
        return _normalize_database_url(database_url)

    os.makedirs(app.instance_path, exist_ok=True)
    return "sqlite:///" + os.path.join(app.instance_path, "formizz.db")


def create_app(config_overrides=None):
    app = Flask(__name__, template_folder="../templates")
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key")
    app.config["SQLALCHEMY_DATABASE_URI"] = _database_uri(app)
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    if config_overrides:
        app.config.update(config_overrides)

    db.init_app(app)

    with app.app_context():
        db.create_all()
        if not app.config.get("TESTING"):
            migrate_legacy_sqlite(app)

    api_key = (os.getenv("GEMINI_API_KEY") or "").strip() or None
    app.config["GEMINI_API_KEY_CONFIGURED"] = bool(api_key)
    app.ai_grader = AIGrader(api_key=api_key, model_name="gemini-3-flash-preview")

    register_auth_routes(app)
    register_quiz_routes(app)
    register_error_handlers(app)
    return app
