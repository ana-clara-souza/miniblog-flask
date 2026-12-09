import re

from mysql.connector import IntegrityError
from werkzeug.security import generate_password_hash

from excecoes import ConflitoError, NaoEncontradoError
from models.postagem import listar_postagens_por_usuario
from models.usuario import (
    buscar_usuario_por_id,
    buscar_usuario_por_username,
    buscar_usuarios,
    inserir_usuario
)
from seguranca import limpar_texto

PADRAO_USERNAME = re.compile(r"^[A-Za-z0-9_]{3,30}$")
MAX_NOME = 100
MAX_TERMO = 100
MIN_SENHA = 8
MAX_SENHA = 128


def pesquisar(termo):
    if termo is None:
        termo = ""

    termo = limpar_texto(termo)

    if len(termo) > MAX_TERMO:
        raise ValueError("Termo de busca inválido.")

    return buscar_usuarios(termo)


def consultar_perfil(usuario_id):
    usuario = buscar_usuario_por_id(usuario_id)

    if usuario is None:
        raise NaoEncontradoError("Usuário não encontrado.")

    return usuario


def consultar_publicacoes(usuario_id):
    if buscar_usuario_por_id(usuario_id) is None:
        raise NaoEncontradoError("Usuário não encontrado.")

    return listar_postagens_por_usuario(usuario_id)


def cadastrar(nome, username, senha):
    if not all(isinstance(campo, str) for campo in (nome, username, senha)):
        raise ValueError("Nome, username e senha são obrigatórios.")

    nome = limpar_texto(nome)
    username = username.strip()

    if not nome or len(nome) > MAX_NOME:
        raise ValueError("O nome deve ter entre 1 e 100 caracteres.")

    if not PADRAO_USERNAME.fullmatch(username):
        raise ValueError(
            "O username deve ter de 3 a 30 caracteres, "
            "usando apenas letras, números e _."
        )

    if not MIN_SENHA <= len(senha) <= MAX_SENHA:
        raise ValueError("A senha deve ter entre 8 e 128 caracteres.")

    if buscar_usuario_por_username(username) is not None:
        raise ConflitoError("Este username já está em uso.")

    try:
        usuario_id = inserir_usuario(nome, username, generate_password_hash(senha))
    except IntegrityError as erro:
        if erro.errno == 1062:
            raise ConflitoError("Este username já está em uso.") from erro
        raise

    return {"id": usuario_id, "nome": nome, "username": username}
