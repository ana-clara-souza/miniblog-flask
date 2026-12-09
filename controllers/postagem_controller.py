from mysql.connector import IntegrityError

from excecoes import NaoEncontradoError
from models.postagem import cadastrar_postagem, listar_postagens
from seguranca import limpar_texto

MAX_CONTEUDO = 280
MAX_PAGINA = 1000000
MAX_LIMITE = 100


def criar(conteudo, usuario_id):
    if not isinstance(conteudo, str):
        raise ValueError("O conteúdo da postagem é obrigatório.")

    conteudo = limpar_texto(conteudo)

    if not conteudo:
        raise ValueError("O conteúdo da postagem é obrigatório.")

    if len(conteudo) > MAX_CONTEUDO:
        raise ValueError("A postagem deve ter no máximo 280 caracteres.")

    try:
        return cadastrar_postagem(conteudo, usuario_id)
    except IntegrityError as erro:
        if erro.errno == 1452:
            raise NaoEncontradoError("Usuário não encontrado. Entre novamente.") from erro
        raise


def validar_paginacao(pagina, limite):
    try:
        pagina = int(pagina)
        limite = int(limite)
    except (TypeError, ValueError):
        raise ValueError("Parâmetros de paginação inválidos.")

    if not 1 <= pagina <= MAX_PAGINA or not 1 <= limite <= MAX_LIMITE:
        raise ValueError("Parâmetros de paginação inválidos.")

    return pagina, limite


def listar(pagina="1", limite="10", termo=None):
    pagina, limite = validar_paginacao(pagina, limite)

    if termo is not None:
        termo = limpar_texto(termo) or None

        if termo is not None and len(termo) > MAX_CONTEUDO:
            raise ValueError("Termo de busca inválido.")

    postagens, total = listar_postagens(pagina, limite, termo)

    total_paginas = (total + limite - 1) // limite

    return {
        "postagens": postagens,
        "pagina": pagina,
        "limite": limite,
        "total": total,
        "total_paginas": total_paginas
    }
