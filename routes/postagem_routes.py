from flask import Blueprint, jsonify, request

from controllers.auth_controller import fazer_logout, usuario_logado_id
from controllers.postagem_controller import criar, listar
from excecoes import NaoEncontradoError
from extensions import limiter
from seguranca import validar_csrf

postagem_routes = Blueprint("postagens", __name__)


@postagem_routes.get("/api/posts")
def listar_postagens():
    try:
        resultado = listar(
            request.args.get("page", "1"),
            request.args.get("limit", "10"),
            request.args.get("q")
        )
    except ValueError as erro:
        return jsonify({"erro": str(erro)}), 400

    return jsonify(resultado), 200


@postagem_routes.post("/api/posts")
@limiter.limit("10 per minute")
def criar_postagem():
    usuario_id = usuario_logado_id()

    if usuario_id is None:
        return jsonify({"erro": "Você precisa estar logado."}), 401

    if not validar_csrf():
        return jsonify({"erro": "Token CSRF inválido."}), 403

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados em formato JSON."}), 400

    try:
        postagem_id = criar(dados.get("conteudo"), usuario_id)
    except ValueError as erro:
        return jsonify({"erro": str(erro)}), 400
    except NaoEncontradoError as erro:
        fazer_logout()
        return jsonify({"erro": str(erro)}), 401

    return jsonify({
        "mensagem": "Postagem criada com sucesso.",
        "id": postagem_id
    }), 201
