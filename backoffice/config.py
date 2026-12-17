import os

from dotenv import load_dotenv

"""	Loads environment variables from .env. """
load_dotenv()


class Config:
    """Used by Flask to securely sign session cookies"""
    SECRET_KEY = os.environ.get("SECRET_KEY")

    """Tells SQLAlchemy which database to connect to"""
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL"
    )

    """Disables unnecessary modification tracking"""
    SQLALCHEMY_TRACK_MODIFICATIONS = False