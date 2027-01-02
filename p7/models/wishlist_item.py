import sqlalchemy as sa
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class WishlistItem(db.Model):
	__tablename__ = "wishlist_items"

	id = db.Column(db.Integer, primary_key=True, autoincrement=True)
	name = db.Column(db.String(120), nullable=False)
	description = db.Column(db.Text, nullable=True)
	link = db.Column(db.String(300), nullable=True)
	sort_order = db.Column(db.Integer, nullable=True)
	purchased = db.Column(
		db.Boolean,
		nullable=False,
		default=False,
		server_default=sa.false(),
	)
	wishlist_id = db.Column(db.Integer, db.ForeignKey("wishlists.id"), nullable=False)

	wishlist = db.relationship("Wishlist", back_populates="items")
