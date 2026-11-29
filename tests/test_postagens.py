import unittest

from unittest.mock import patch
from app import app


class TestPostagens(unittest.TestCase):

    def setUp(self):

        app.config.update(
            TESTING=True,
            SECRET_KEY="somente-testes"
        )

        self.client = app.test_client()


    def autenticar(self):

        with self.client.session_transaction() as sessao:

            sessao["user_id"] = 1

            sessao["csrf_token"] = "teste"


    @patch(
        "controllers.postagem_controller.listar_postagens",
        return_value=([{"id": 1}], 21)
    )
    def test_listagem(self, model):

        resposta = self.client.get(
            "/api/posts?page=2&limit=10"
        )

        self.assertEqual(resposta.status_code, 200)

        self.assertEqual(
            resposta.json["total_paginas"], 3
        )

        model.assert_called_once_with(2, 10, None)


    @patch(
        "controllers.postagem_controller.listar_postagens",
        return_value=([], 0)
    )
    def test_busca(self, model):

        resposta = self.client.get(
            "/api/posts/search/Flask"
        )

        self.assertEqual(resposta.status_code, 200)

        self.assertEqual(resposta.json["total"], 0)

        model.assert_called_once_with(1, 10, "Flask")


    def test_paginacao_invalida(self):

        for query in ("page=0", "limit=101", "page=abc"):

            resposta = self.client.get(
                "/api/posts?" + query
            )

            self.assertEqual(resposta.status_code, 400)


    def test_sem_login(self):

        resposta = self.client.post(
            "/api/posts",
            json={"conteudo": "Oi"}
        )

        self.assertEqual(resposta.status_code, 401)


    def test_sem_csrf(self):

        self.autenticar()

        resposta = self.client.post(
            "/api/posts",
            json={"conteudo": "Oi"}
        )

        self.assertEqual(resposta.status_code, 403)


    def test_conteudo_invalido(self):

        self.autenticar()

        for dados in (
            {"conteudo": " "},
            {"conteudo": 1},
            {"conteudo": "a" * 281},
            []
        ):

            resposta = self.client.post(

                "/api/posts",

                json=dados,

                headers={
                    "X-CSRF-Token": "teste"
                }
            )

            self.assertEqual(resposta.status_code, 400)


    @patch(
        "controllers.postagem_controller.cadastrar_postagem",
        return_value=42
    )
    def test_publicacao(self, model):

        self.autenticar()

        resposta = self.client.post(

            "/api/posts",

            json={
                "conteudo": " Oi ",
                "usuario_id": 999
            },

            headers={
                "X-CSRF-Token": "teste"
            }
        )

        self.assertEqual(resposta.status_code, 201)

        self.assertEqual(resposta.json["id"], 42)

        model.assert_called_once_with("Oi", 1)


if __name__ == "__main__":

    unittest.main()