from flask import Flask, jsonify
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate

from config import Config
from controllers import auth_bp, item_bp, spec, wishlist_bp
from models import db

migrate = Migrate()
jwt = JWTManager()


def create_app():
	app = Flask(__name__)
	app.config.from_object(Config)

	db.init_app(app)
	migrate.init_app(app, db)
	jwt.init_app(app)

	@jwt.unauthorized_loader
	def resposta_sem_token(motivo):
		return jsonify({"erro": "Autenticação necessária. Envie um token JWT válido."}), 401

	@jwt.invalid_token_loader
	def resposta_token_invalido(motivo):
		return jsonify({"erro": "Token JWT inválido."}), 401

	@jwt.expired_token_loader
	def resposta_token_expirado(jwt_header, jwt_payload):
		return jsonify({"erro": "Token JWT expirado."}), 401

	app.register_blueprint(auth_bp)
	app.register_blueprint(wishlist_bp)
	app.register_blueprint(item_bp)

	spec.register(app)
	return app
