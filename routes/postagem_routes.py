from flask import Blueprint, request, jsonify, session, current_app
from mysql.connector import Error, IntegrityError

from controllers.postagem_controller import criar, listar
from routes.auth_routes import validar_csrf


postagem_routes = Blueprint("postagens", __name__)


def consultar(termo=None):

    try:
        pagina = int(request.args.get("page", "1"))
        limite = int(request.args.get("limit", "10"))

        if not 1 <= pagina <= 1000000 or not 1 <= limite <= 100:
            raise ValueError

    except ValueError:
        return jsonify({
            "erro": "Parâmetros de paginação inválidos."
        }), 400

    if termo is not None:
        termo = termo.strip()

        if not termo or len(termo) > 280:
            return jsonify({
                "erro": "Termo de busca inválido."
            }), 400

    return jsonify(listar(pagina, limite, termo)), 200


@postagem_routes.get("/api/posts")
@postagem_routes.get("/postagens")
def listar_todas():

    return consultar()


@postagem_routes.get("/api/posts/search/<path:termo>")
def pesquisar(termo):

    return consultar(termo)


@postagem_routes.post("/api/posts")
@postagem_routes.post("/postagens")
def cadastrar():

    usuario_id = session.get("user_id")

    if usuario_id is None:
        return jsonify({
            "erro": "Você precisa estar logado."
        }), 401

    if not validar_csrf():
        return jsonify({
            "erro": "Token CSRF inválido."
        }), 403

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "Envie os dados em formato JSON."
        }), 400

    try:
        postagem_id = criar(
            dados.get("conteudo"),
            usuario_id
        )

    except ValueError as erro:
        return jsonify({
            "erro": str(erro)
        }), 400

    except IntegrityError as erro:

        if erro.errno == 1452:
            session.clear()

            return jsonify({
                "erro": "Usuário não encontrado. Entre novamente."
            }), 401

        raise

    return jsonify({
        "mensagem": "Postagem criada com sucesso.",
        "id": postagem_id
    }), 201


@postagem_routes.errorhandler(Error)
def erro_banco(erro):

    current_app.logger.error(
        "Erro no banco de dados: %s", erro.errno
    )

    return jsonify({
        "erro": "Não foi possível acessar o banco de dados."
    }), 500