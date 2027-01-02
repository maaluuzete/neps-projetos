from models.wishlist_item import db


class Wishlist(db.Model):
	__tablename__ = "wishlists"

	id = db.Column(db.Integer, primary_key=True, autoincrement=True)
	name = db.Column(db.String(120), nullable=False)
	user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

	owner = db.relationship("User", back_populates="wishlists")
	items = db.relationship(
		"WishlistItem",
		back_populates="wishlist",
		cascade="all, delete-orphan",
		lazy=True,
	)
