import os

from flask import Flask, jsonify, render_template, request
from mysql.connector import Error
from werkzeug.exceptions import HTTPException

from config import Config
from extensions import limiter
from routes.auth_routes import auth_routes
from routes.postagem_routes import postagem_routes
from routes.usuario_routes import usuario_routes
from seguranca import aplicar_cabecalhos

app = Flask(__name__)
app.config.from_object(Config)

limiter.init_app(app)


@app.get("/")
def inicio():
    return render_template("index.html")


@app.get("/users")
def pagina_usuarios():
    return render_template("users.html")


@app.get("/profile/<int:usuario_id>")
def pagina_perfil(usuario_id):
    return render_template("profile.html")


@app.get("/login")
def pagina_login():
    return render_template("login.html")


@app.get("/signup")
def pagina_cadastro():
    return render_template("signup.html")


@app.get("/api/health")
@limiter.exempt
def status_api():
    return jsonify({"mensagem": "API do Miniblog funcionando!"})


app.register_blueprint(usuario_routes)
app.register_blueprint(auth_routes)
app.register_blueprint(postagem_routes)


@app.after_request
def cabecalhos_seguranca(resposta):
    return aplicar_cabecalhos(resposta)


@app.errorhandler(429)
def limite_excedido(erro):
    return jsonify({
        "erro": "Muitas requisições. Tente novamente mais tarde."
    }), 429


@app.errorhandler(Error)
def erro_banco(erro):
    app.logger.error("Erro no banco de dados: %s", erro.errno)

    return jsonify({
        "erro": "Não foi possível acessar o banco de dados."
    }), 500


MENSAGENS_HTTP = {
    400: "Requisição inválida.",
    404: "Recurso não encontrado.",
    405: "Método não permitido para este recurso.",
    413: "Requisição muito grande."
}


@app.errorhandler(HTTPException)
def erro_http(erro):
    if request.path.startswith("/api/"):
        mensagem = MENSAGENS_HTTP.get(erro.code, erro.description)
        return jsonify({"erro": mensagem}), erro.code

    return erro


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG", "true").lower() == "true")
