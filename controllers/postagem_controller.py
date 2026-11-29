from models.postagem import cadastrar_postagem
from models.postagem import listar_postagens

MAX_CONTEUDO = 280


def criar(conteudo, usuario_id):

    if not isinstance(conteudo, str) or not conteudo.strip():
        raise ValueError("O conteúdo da postagem é obrigatório.")

    conteudo = conteudo.strip()

    if len(conteudo) > MAX_CONTEUDO:
        raise ValueError(
            "A postagem deve ter no máximo 280 caracteres."
        )

    return cadastrar_postagem(conteudo, usuario_id)


def listar(pagina, limite, termo=None):

    postagens, total = listar_postagens(
        pagina, limite, termo
    )

    total_paginas = (total + limite - 1) // limite

    return {
        "postagens": postagens,
        "pagina": pagina,
        "limite": limite,
        "total": total,
        "total_paginas": total_paginas
    }