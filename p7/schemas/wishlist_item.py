from pydantic import BaseModel, ConfigDict


class WishlistItemCreate(BaseModel):
	name: str
	description: str | None = None
	link: str | None = None
	sort_order: int | None = None


class WishlistItemUpdate(BaseModel):
	name: str | None = None
	description: str | None = None
	link: str | None = None
	sort_order: int | None = None
	purchased: bool | None = None


class WishlistItemResponse(BaseModel):
	model_config = ConfigDict(from_attributes=True)

	id: int
	name: str
	description: str | None = None
	link: str | None = None
	sort_order: int | None = None
	purchased: bool
	wishlist_id: int


class WishlistItemListResponse(BaseModel):
	items: list[WishlistItemResponse]


class MensagemSucesso(BaseModel):
	id: int
	msg: str
