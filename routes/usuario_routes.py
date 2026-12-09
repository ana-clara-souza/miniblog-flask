from flask import Blueprint, jsonify, request

from controllers.usuario_controller import (
    cadastrar,
    consultar_perfil,
    consultar_publicacoes,
    pesquisar
)
from excecoes import ConflitoError, NaoEncontradoError
from extensions import limiter
from seguranca import validar_csrf

usuario_routes = Blueprint("usuarios", __name__)


@usuario_routes.get("/api/users")
def listar_usuarios():
    try:
        usuarios = pesquisar(request.args.get("q"))
    except ValueError as erro:
        return jsonify({"erro": str(erro)}), 400

    return jsonify(usuarios), 200


@usuario_routes.post("/api/users")
@limiter.limit("3 per minute; 10 per hour")
def criar_usuario():
    if not validar_csrf():
        return jsonify({"erro": "Token CSRF inválido."}), 403

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados em formato JSON."}), 400

    try:
        usuario = cadastrar(
            dados.get("nome"),
            dados.get("username"),
            dados.get("password")
        )
    except ValueError as erro:
        return jsonify({"erro": str(erro)}), 400
    except ConflitoError as erro:
        return jsonify({"erro": str(erro)}), 409

    return jsonify({
        "mensagem": "Cadastro realizado com sucesso.",
        "usuario": usuario
    }), 201, {"Location": f"/api/users/{usuario['id']}"}


@usuario_routes.get("/api/users/<int:usuario_id>")
def obter_usuario(usuario_id):
    try:
        usuario = consultar_perfil(usuario_id)
    except NaoEncontradoError as erro:
        return jsonify({"erro": str(erro)}), 404

    return jsonify(usuario), 200


@usuario_routes.get("/api/users/<int:usuario_id>/posts")
def listar_postagens_usuario(usuario_id):
    try:
        postagens = consultar_publicacoes(usuario_id)
    except NaoEncontradoError as erro:
        return jsonify({"erro": str(erro)}), 404

    return jsonify(postagens), 200
