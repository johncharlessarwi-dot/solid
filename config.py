import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent


def validate_secret_key(secret_key, environment):
    """Reject known development keys and short secrets in production."""
    normalized_environment = environment.strip().lower() if isinstance(environment, str) else ""
    if normalized_environment in {"production", "prod"}:
        if (
            not isinstance(secret_key, str)
            or len(secret_key.strip()) < 32
            or secret_key.strip().lower() in {"", "dev-change-me", "change-me", "secret"}
        ):
            raise RuntimeError(
                "Production requires a strong SECRET_KEY of at least 32 characters."
            )
    return secret_key

def secure_cookie_settings(environment):
    """Return cookie transport settings appropriate for the deployment environment."""
    normalized_environment = environment.strip().lower() if isinstance(environment, str) else ""
    secure = normalized_environment in {"production", "prod"}
    return {
        "SESSION_COOKIE_SECURE": secure,
        "REMEMBER_COOKIE_SECURE": secure,
    }


class Config:
    APP_NAME = os.getenv("APP_NAME", "JOHN ONLINE SERVICES & APPLICATIONS")
    APP_ENV = os.getenv("APP_ENV", os.getenv("FLASK_ENV", "development"))
    SECRET_KEY = validate_secret_key(os.getenv("SECRET_KEY", "dev-change-me"), APP_ENV)
    COOKIE_SECURITY = secure_cookie_settings(APP_ENV)
    SESSION_COOKIE_SECURE = COOKIE_SECURITY["SESSION_COOKIE_SECURE"]
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    REMEMBER_COOKIE_SECURE = COOKIE_SECURITY["REMEMBER_COOKIE_SECURE"]
    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_SAMESITE = "Lax"
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL", f"sqlite:///{BASE_DIR / 'instance' / 'john_online_services.db'}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAX_CONTENT_LENGTH = int(os.getenv("MAX_CONTENT_LENGTH", 16 * 1024 * 1024))
    UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", str(BASE_DIR / "app" / "uploads"))
    BASE_URL = os.getenv("BASE_URL", "http://localhost:5000")

    STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY", "")
    STRIPE_PUBLIC_KEY = os.getenv("STRIPE_PUBLIC_KEY", "")
    STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET", "")
    STRIPE_MIN_USD = max(int(os.getenv("STRIPE_MIN_USD", 50)), 50)  # in cents; Stripe USD minimum is $0.50

    ALLOWED_EXTENSIONS = {"pdf", "docx", "jpg", "jpeg", "png", "zip"}
