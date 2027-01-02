from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token
from pydantic import BaseModel
from spectree import Response, SpecTree
from spectree.models import SecurityScheme, SecuritySchemeData

from models.user import User
from models.wishlist_item import db
from schemas.auth import TokenResponse, UserLogin, UserRegister, UserResponse

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")
spec = SpecTree(
	"flask",
	title="Lista de Desejos API",
	version="2.0.0",
	security_schemes=[
		SecurityScheme(
			name="bearerAuth",
			data=SecuritySchemeData(
				type="http",
				scheme="bearer",
				bearer_format="JWT",
			),
		)
	],
)


class ErroResposta(BaseModel):
	erro: str


@auth_bp.post("/register")
@spec.validate(
	json=UserRegister,
	resp=Response(HTTP_201=UserResponse, HTTP_400=ErroResposta, HTTP_409=ErroResposta),
	tags=["Auth"],
)
def registrar():
	dados = request.context.json
	nome_usuario = dados.username.strip()
	senha = dados.password

	if not nome_usuario or not senha:
		return jsonify({"erro": "Usuário e senha são obrigatórios."}), 400

	existente = User.query.filter_by(username=nome_usuario).first()
	if existente:
		return jsonify({"erro": "Nome de usuário já está em uso."}), 409

	usuario = User(username=nome_usuario)
	usuario.set_password(senha)
	db.session.add(usuario)
	db.session.commit()

	resposta = UserResponse.model_validate(usuario)
	return jsonify(resposta.model_dump()), 201


@auth_bp.post("/login")
@spec.validate(
	json=UserLogin,
	resp=Response(HTTP_200=TokenResponse, HTTP_401=ErroResposta),
	tags=["Auth"],
)
def login():
	dados = request.context.json
	nome_usuario = dados.username.strip()
	senha = dados.password

	usuario = User.query.filter_by(username=nome_usuario).first()
	if not usuario or not usuario.check_password(senha):
		return jsonify({"erro": "Credenciais inválidas."}), 401

	token = create_access_token(identity=str(usuario.id))
	resposta = TokenResponse(
		access_token=token,
		user=UserResponse.model_validate(usuario),
	)
	return jsonify(resposta.model_dump()), 200
