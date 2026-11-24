from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "mensagem": "API do Miniblog funcionando!"
    })


if __name__ == "__main__":
    app.run(debug=True)