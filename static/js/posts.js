const el = id => document.getElementById(id);

let pagina = 1;
let termo = "";
let csrf = null;
let consulta = 0;

const limite = 10;


async function api(url, opcoes = {}) {

    const resposta = await fetch(url, opcoes);
    const dados = await resposta.json();

    if (!resposta.ok) {
        throw new Error(
            dados.erro || "Erro na requisição."
        );
    }

    return dados;
}


async function carregarSessao() {

    const dados = await api("/api/session");

    csrf = dados.csrf_token;

    el("form-publicar").hidden = !dados.autenticado;

    el("aviso-login").hidden = dados.autenticado;

    el("entrar").hidden = dados.autenticado;

    el("cadastrar").hidden = dados.autenticado;

    el("sair").hidden = !dados.autenticado;

    el("conta").textContent = dados.autenticado
        ? `Olá, ${dados.usuario.nome}`
        : "";
}


function exibirPostagem(post) {

    const artigo = document.createElement("article");

    artigo.className = "postagem";

    const autor = document.createElement("a");

    autor.href = `/profile/${Number(post.usuario_id)}`;

    autor.textContent = `@${post.username}`;

    const texto = document.createElement("p");

    texto.textContent = post.conteudo;

    const data = document.createElement("small");

    data.textContent = post.data_criacao;

    artigo.append(autor, texto, data);

    return artigo;
}


async function carregarPostagens() {

    const atual = ++consulta;

    el("anterior").disabled = true;
    el("proxima").disabled = true;

    el("status-feed").textContent = "Carregando...";

    const parametros = new URLSearchParams({
        page: pagina,
        limit: limite
    });

    if (termo) {
        parametros.set("q", termo);
    }

    try {

        const dados = await api(
            `/api/posts?${parametros}`
        );

        if (atual !== consulta) return;

        el("postagens").replaceChildren(
            ...dados.postagens.map(exibirPostagem)
        );

        el("status-feed").textContent =
            dados.postagens.length
                ? `${dados.total} postagem(ns)`
                : "Nenhuma postagem encontrada.";

        el("pagina").textContent =
            dados.total_paginas
                ? `Página ${dados.pagina} de ${dados.total_paginas}`
                : "Sem páginas";

        el("anterior").disabled = pagina <= 1;

        el("proxima").disabled =
            pagina >= dados.total_paginas;

    } catch (erro) {

        if (atual !== consulta) return;

        el("postagens").replaceChildren();

        el("pagina").textContent = "";

        el("status-feed").textContent = erro.message;
    }
}


el("form-busca").addEventListener("submit", evento => {

    evento.preventDefault();

    termo = el("termo").value.trim();

    pagina = 1;

    carregarPostagens();
});


el("limpar").addEventListener("click", () => {

    el("termo").value = "";

    termo = "";

    pagina = 1;

    carregarPostagens();
});


el("anterior").addEventListener("click", () => {

    pagina--;

    carregarPostagens();
});


el("proxima").addEventListener("click", () => {

    pagina++;

    carregarPostagens();
});


el("form-publicar").addEventListener(
    "submit", async evento => {

        evento.preventDefault();

        const botao =
            evento.currentTarget.querySelector("button");

        botao.disabled = true;

        try {

            await carregarSessao();

            const dados = await api("/api/posts", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json",
                    "X-CSRF-Token": csrf
                },

                body: JSON.stringify({
                    conteudo: el("conteudo").value
                })
            });

            el("mensagem-publicacao").textContent =
                dados.mensagem;

            el("conteudo").value = "";

            el("termo").value = "";

            termo = "";

            pagina = 1;

            await carregarPostagens();

        } catch (erro) {

            el("mensagem-publicacao").textContent =
                erro.message;

        } finally {

            botao.disabled = false;
        }
    }
);


el("sair").addEventListener("click", async () => {

    try {

        await carregarSessao();

        await api("/api/session", {

            method: "DELETE",

            headers: {
                "X-CSRF-Token": csrf
            }
        });

        await carregarSessao();

    } catch (erro) {

        el("mensagem-publicacao").textContent =
            erro.message;
    }
});


carregarSessao().catch(erro => {

    el("mensagem-publicacao").textContent =
        erro.message;
});


carregarPostagens();