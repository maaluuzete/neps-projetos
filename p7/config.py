import os
import secrets
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
	SQLALCHEMY_DATABASE_URI = os.getenv(
		"DATABASE_URL",
		f"sqlite:///{os.path.join(BASE_DIR, 'wishlist.db')}",
	)
	SQLALCHEMY_TRACK_MODIFICATIONS = False
	JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY") or secrets.token_hex(32)
