from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from pydantic import BaseModel
from spectree import Response

from controllers.auth import spec
from controllers.wishlist import _buscar_lista_do_usuario
from models.wishlist_item import WishlistItem, db
from schemas.wishlist_item import (
	MensagemSucesso,
	WishlistItemCreate,
	WishlistItemListResponse,
	WishlistItemResponse,
	WishlistItemUpdate,
)

item_bp = Blueprint("wishlist_items", __name__, url_prefix="/api/wishlists/<int:wishlist_id>/items")


class ErroResposta(BaseModel):
	erro: str


def _buscar_item_da_lista(wishlist_id, item_id):
	lista, erro = _buscar_lista_do_usuario(wishlist_id)
	if erro:
		return None, erro

	item = db.session.get(WishlistItem, item_id)
	if not item or item.wishlist_id != lista.id:
		return None, (jsonify({"erro": "Item não encontrado nesta lista de desejos."}), 404)

	return item, None


@item_bp.post("")
@jwt_required()
@spec.validate(
	json=WishlistItemCreate,
	resp=Response(HTTP_201=MensagemSucesso, HTTP_400=ErroResposta, HTTP_403=ErroResposta, HTTP_404=ErroResposta),
	security={"bearerAuth": []},
	tags=["Wishlist Items"],
)
def criar_item(wishlist_id):
	lista, erro = _buscar_lista_do_usuario(wishlist_id)
	if erro:
		return erro

	dados = request.context.json
	nome = dados.name.strip()
	if not nome:
		return jsonify({"erro": "O campo 'name' é obrigatório."}), 400

	item = WishlistItem(
		name=nome,
		description=dados.description,
		link=dados.link,
		sort_order=dados.sort_order,
		wishlist_id=lista.id,
	)
	db.session.add(item)
	db.session.commit()

	resposta = MensagemSucesso(id=item.id, msg="Item criado com sucesso.")
	return jsonify(resposta.model_dump()), 201


@item_bp.get("")
@jwt_required()
@spec.validate(
	resp=Response(HTTP_200=WishlistItemListResponse, HTTP_403=ErroResposta, HTTP_404=ErroResposta),
	security={"bearerAuth": []},
	tags=["Wishlist Items"],
)
def listar_itens(wishlist_id):
	lista, erro = _buscar_lista_do_usuario(wishlist_id)
	if erro:
		return erro

	itens = (
		WishlistItem.query.filter_by(wishlist_id=lista.id)
		.order_by(WishlistItem.sort_order.asc().nullslast(), WishlistItem.id.asc())
		.all()
	)
	dados = [WishlistItemResponse.model_validate(item) for item in itens]
	return jsonify(WishlistItemListResponse(items=dados).model_dump()), 200


@item_bp.get("/<int:item_id>")
@jwt_required()
@spec.validate(
	resp=Response(HTTP_200=WishlistItemResponse, HTTP_403=ErroResposta, HTTP_404=ErroResposta),
	security={"bearerAuth": []},
	tags=["Wishlist Items"],
)
def obter_item(wishlist_id, item_id):
	item, erro = _buscar_item_da_lista(wishlist_id, item_id)
	if erro:
		return erro
	return jsonify(WishlistItemResponse.model_validate(item).model_dump()), 200


@item_bp.put("/<int:item_id>")
@jwt_required()
@spec.validate(
	json=WishlistItemUpdate,
	resp=Response(HTTP_200=WishlistItemResponse, HTTP_400=ErroResposta, HTTP_403=ErroResposta, HTTP_404=ErroResposta),
	security={"bearerAuth": []},
	tags=["Wishlist Items"],
)
def atualizar_item(wishlist_id, item_id):
	item, erro = _buscar_item_da_lista(wishlist_id, item_id)
	if erro:
		return erro

	dados = request.context.json

	if dados.name is not None:
		nome = dados.name.strip()
		if not nome:
			return jsonify({"erro": "O campo 'name' não pode ficar vazio."}), 400
		item.name = nome

	if dados.description is not None:
		item.description = dados.description

	if dados.link is not None:
		item.link = dados.link

	if dados.sort_order is not None:
		item.sort_order = dados.sort_order

	if dados.purchased is not None:
		item.purchased = dados.purchased

	db.session.commit()
	return jsonify(WishlistItemResponse.model_validate(item).model_dump()), 200


@item_bp.delete("/<int:item_id>")
@jwt_required()
@spec.validate(
	resp=Response(HTTP_200=MensagemSucesso, HTTP_403=ErroResposta, HTTP_404=ErroResposta),
	security={"bearerAuth": []},
	tags=["Wishlist Items"],
)
def remover_item(wishlist_id, item_id):
	item, erro = _buscar_item_da_lista(wishlist_id, item_id)
	if erro:
		return erro

	db.session.delete(item)
	db.session.commit()

	resposta = MensagemSucesso(id=item_id, msg="Item removido com sucesso.")
	return jsonify(resposta.model_dump()), 200
