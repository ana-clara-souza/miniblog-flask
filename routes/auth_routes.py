from flask import Blueprint, jsonify, request

from controllers.auth_controller import consultar_sessao, fazer_login, fazer_logout
from extensions import limiter
from seguranca import gerar_csrf, obter_csrf, validar_csrf

auth_routes = Blueprint("autenticacao", __name__)


@auth_routes.get("/api/session")
def estado_sessao():
    usuario = consultar_sessao()

    return jsonify({
        "autenticado": usuario is not None,
        "usuario": usuario,
        "csrf_token": obter_csrf()
    }), 200


@auth_routes.post("/api/session")
@limiter.limit("5 per minute; 20 per hour")
def criar_sessao():
    if not validar_csrf():
        return jsonify({"erro": "Token CSRF inválido."}), 403

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados em formato JSON."}), 400

    try:
        usuario = fazer_login(dados.get("username"), dados.get("password"))
    except ValueError as erro:
        return jsonify({"erro": str(erro)}), 400

    if usuario is None:
        return jsonify({"erro": "Usuário ou senha incorretos."}), 401

    return jsonify({
        "mensagem": "Login realizado com sucesso.",
        "usuario": usuario,
        "csrf_token": gerar_csrf()
    }), 200


@auth_routes.delete("/api/session")
def remover_sessao():
    if not validar_csrf():
        return jsonify({"erro": "Token CSRF inválido."}), 403

    fazer_logout()

    return jsonify({
        "mensagem": "Logout realizado com sucesso.",
        "csrf_token": gerar_csrf()
    }), 200
