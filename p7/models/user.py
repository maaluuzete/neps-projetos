from werkzeug.security import check_password_hash, generate_password_hash
from models.wishlist_item import db


class User(db.Model):
	__tablename__ = "users"

	id = db.Column(db.Integer, primary_key=True, autoincrement=True)
	username = db.Column(db.String(80), unique=True, nullable=False)
	password_hash = db.Column(db.String(255), nullable=False)

	wishlists = db.relationship(
		"Wishlist",
		back_populates="owner",
		cascade="all, delete-orphan",
		lazy=True,
	)

	def set_password(self, senha):
		self.password_hash = generate_password_hash(senha)

	def check_password(self, senha):
		return check_password_hash(self.password_hash, senha)
