import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DB = os.path.normpath(os.path.join(BASE_DIR, "..", "WEB_END", "app", "ems_database.db"))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "attendance-microservice-secret")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        f"sqlite:///{DEFAULT_DB}"
    )
