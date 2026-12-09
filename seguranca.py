import hmac
import html
import secrets

import bleach
from flask import request, session

MAX_ITERACOES_LIMPEZA = 10


def gerar_csrf():
    token = secrets.token_urlsafe(32)
    session["csrf_token"] = token
    return token


def obter_csrf():
    if "csrf_token" not in session:
        return gerar_csrf()
    return session["csrf_token"]


def validar_csrf():
    token = request.headers.get("X-CSRF-Token")
    token_sessao = session.get("csrf_token")

    return bool(
        token
        and token_sessao
        and hmac.compare_digest(token, token_sessao)
    )


def limpar_texto(texto):
    atual = texto

    for _ in range(MAX_ITERACOES_LIMPEZA):
        limpo = html.unescape(
            bleach.clean(atual, tags=[], attributes={}, strip=True, strip_comments=True)
        )

        if limpo == atual:
            return limpo.strip()

        atual = limpo

    raise ValueError("O texto contém conteúdo não permitido.")


def aplicar_cabecalhos(resposta):
    resposta.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self'; "
        "style-src 'self'; "
        "img-src 'self' data:; "
        "object-src 'none'; "
        "base-uri 'self'; "
        "form-action 'self'; "
        "frame-ancestors 'none'"
    )
    resposta.headers["X-Content-Type-Options"] = "nosniff"
    resposta.headers["X-Frame-Options"] = "DENY"
    resposta.headers["Referrer-Policy"] = "same-origin"
    return resposta
