from schemas.auth import TokenResponse, UserLogin, UserRegister, UserResponse
from schemas.wishlist import (
	WishlistCreate,
	WishlistListResponse,
	WishlistResponse,
	WishlistUpdate,
)
from schemas.wishlist_item import (
	MensagemSucesso,
	WishlistItemCreate,
	WishlistItemListResponse,
	WishlistItemResponse,
	WishlistItemUpdate,
)

__all__ = [
	"MensagemSucesso",
	"TokenResponse",
	"UserLogin",
	"UserRegister",
	"UserResponse",
	"WishlistCreate",
	"WishlistItemCreate",
	"WishlistItemListResponse",
	"WishlistItemResponse",
	"WishlistItemUpdate",
	"WishlistListResponse",
	"WishlistResponse",
	"WishlistUpdate",
]
