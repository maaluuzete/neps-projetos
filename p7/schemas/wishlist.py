from pydantic import BaseModel, ConfigDict
from schemas.wishlist_item import WishlistItemResponse


class WishlistCreate(BaseModel):
	name: str


class WishlistUpdate(BaseModel):
	name: str


class WishlistResponse(BaseModel):
	model_config = ConfigDict(from_attributes=True)

	id: int
	name: str
	user_id: int
	items: list[WishlistItemResponse] = []


class WishlistListResponse(BaseModel):
	wishlists: list[WishlistResponse]
