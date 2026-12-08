from models.usuario import (
    buscar_usuarios,
    buscar_usuario_por_id
)
from models.postagem import listar_postagens_por_usuario


def pesquisar(termo):
    return buscar_usuarios(termo)


def consultar_perfil(usuario_id):
    return buscar_usuario_por_id(usuario_id)


def consultar_publicacoes(usuario_id):
    return listar_postagens_por_usuario(usuario_id)