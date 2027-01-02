from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required
from pydantic import BaseModel
from spectree import Response

from controllers.auth import spec
from models.wishlist import Wishlist
from models.wishlist_item import db
from schemas.wishlist import (
	WishlistCreate,
	WishlistListResponse,
	WishlistResponse,
	WishlistUpdate,
)
from schemas.wishlist_item import MensagemSucesso

wishlist_bp = Blueprint("wishlists", __name__, url_prefix="/api/wishlists")


class ErroResposta(BaseModel):
	erro: str


def _buscar_lista_do_usuario(wishlist_id):
	user_id = int(get_jwt_identity())
	lista = db.session.get(Wishlist, wishlist_id)
	if not lista:
		return None, (jsonify({"erro": "Lista de desejos não encontrada."}), 404)
	if lista.user_id != user_id:
		return None, (jsonify({"erro": "Acesso negado a esta lista de desejos."}), 403)
	return lista, None


@wishlist_bp.post("")
@jwt_required()
@spec.validate(
	json=WishlistCreate,
	resp=Response(HTTP_201=MensagemSucesso, HTTP_400=ErroResposta),
	security={"bearerAuth": []},
	tags=["Wishlists"],
)
def criar_lista():
	dados = request.context.json
	nome = dados.name.strip()
	if not nome:
		return jsonify({"erro": "O campo 'name' é obrigatório."}), 400

	user_id = int(get_jwt_identity())
	lista = Wishlist(name=nome, user_id=user_id)
	db.session.add(lista)
	db.session.commit()

	resposta = MensagemSucesso(id=lista.id, msg="Lista de desejos criada com sucesso.")
	return jsonify(resposta.model_dump()), 201


@wishlist_bp.get("")
@jwt_required()
@spec.validate(
	resp=Response(HTTP_200=WishlistListResponse),
	security={"bearerAuth": []},
	tags=["Wishlists"],
)
def listar_listas():
	user_id = int(get_jwt_identity())
	listas = Wishlist.query.filter_by(user_id=user_id).order_by(Wishlist.id.asc()).all()
	dados = [WishlistResponse.model_validate(lista) for lista in listas]
	return jsonify(WishlistListResponse(wishlists=dados).model_dump()), 200


@wishlist_bp.get("/<int:wishlist_id>")
@jwt_required()
@spec.validate(
	resp=Response(HTTP_200=WishlistResponse, HTTP_403=ErroResposta, HTTP_404=ErroResposta),
	security={"bearerAuth": []},
	tags=["Wishlists"],
)
def obter_lista(wishlist_id):
	lista, erro = _buscar_lista_do_usuario(wishlist_id)
	if erro:
		return erro
	return jsonify(WishlistResponse.model_validate(lista).model_dump()), 200


@wishlist_bp.put("/<int:wishlist_id>")
@jwt_required()
@spec.validate(
	json=WishlistUpdate,
	resp=Response(HTTP_200=WishlistResponse, HTTP_400=ErroResposta, HTTP_403=ErroResposta, HTTP_404=ErroResposta),
	security={"bearerAuth": []},
	tags=["Wishlists"],
)
def atualizar_lista(wishlist_id):
	lista, erro = _buscar_lista_do_usuario(wishlist_id)
	if erro:
		return erro

	dados = request.context.json
	nome = dados.name.strip()
	if not nome:
		return jsonify({"erro": "O campo 'name' é obrigatório."}), 400

	lista.name = nome
	db.session.commit()
	return jsonify(WishlistResponse.model_validate(lista).model_dump()), 200


@wishlist_bp.delete("/<int:wishlist_id>")
@jwt_required()
@spec.validate(
	resp=Response(HTTP_200=MensagemSucesso, HTTP_403=ErroResposta, HTTP_404=ErroResposta),
	security={"bearerAuth": []},
	tags=["Wishlists"],
)
def remover_lista(wishlist_id):
	lista, erro = _buscar_lista_do_usuario(wishlist_id)
	if erro:
		return erro

	db.session.delete(lista)
	db.session.commit()

	resposta = MensagemSucesso(id=wishlist_id, msg="Lista de desejos removida com sucesso.")
	return jsonify(resposta.model_dump()), 200
