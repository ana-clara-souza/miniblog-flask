from flask import session
from werkzeug.security import check_password_hash

from models.usuario import buscar_usuario_por_id, buscar_usuario_por_username


def fazer_login(username, senha):
    if not isinstance(username, str) or not isinstance(senha, str):
        raise ValueError("Username e senha são obrigatórios.")

    username = username.strip()

    if not username or not senha:
        raise ValueError("Username e senha são obrigatórios.")

    usuario = buscar_usuario_por_username(username)

    if usuario is None or not check_password_hash(usuario["senha"], senha):
        return None

    usuario.pop("senha")

    session.clear()
    session["user_id"] = usuario["id"]

    return usuario


def consultar_sessao():
    usuario_id = session.get("user_id")

    if usuario_id is None:
        return None

    usuario = buscar_usuario_por_id(usuario_id)

    if usuario is None:
        session.pop("user_id", None)

    return usuario


def usuario_logado_id():
    return session.get("user_id")


def fazer_logout():
    session.clear()
