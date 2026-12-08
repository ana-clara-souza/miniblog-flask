from flask import session
from werkzeug.security import check_password_hash

from models.usuario import (
    buscar_usuario_por_id,
    buscar_usuario_por_username
)


def autenticar(username, senha):
    usuario = buscar_usuario_por_username(username)

    if usuario is None:
        return None

    if not check_password_hash(usuario["senha"], senha):
        return None

    usuario.pop("senha")

    return usuario


def fazer_login(username, senha):
    usuario = autenticar(username, senha)

    if usuario is None:
        return None

    session.clear()
    session["user_id"] = usuario["id"]

    return usuario


def consultar_sessao():
    usuario_id = session.get("user_id")

    if usuario_id is None:
        return None

    return buscar_usuario_por_id(usuario_id)


def fazer_logout():
    session.clear()