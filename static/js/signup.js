const campo = id => document.getElementById(id);

async function criarConta(evento) {
    evento.preventDefault();

    const nome = campo("cadastro-nome").value.trim();
    const username = campo("cadastro-username").value.trim();
    const senha = campo("cadastro-password").value;
    const confirmacao = campo("cadastro-confirmacao").value;
    const mensagem = campo("mensagem-cadastro");
    const botao = campo("botao-cadastro");

    if (!nome || !username || !senha) {
        mensagem.textContent = "Preencha nome, username e senha.";
        return;
    }

    if (!/^[A-Za-z0-9_]{3,30}$/.test(username)) {
        mensagem.textContent = "O username deve ter de 3 a 30 caracteres, usando apenas letras, números e _.";
        return;
    }

    if (senha.length < 8) {
        mensagem.textContent = "A senha deve ter pelo menos 8 caracteres.";
        return;
    }

    if (senha !== confirmacao) {
        mensagem.textContent = "As senhas não conferem.";
        return;
    }

    botao.disabled = true;

    try {
        const respostaSessao = await fetch("/api/session");
        const dadosSessao = await respostaSessao.json();

        const resposta = await fetch("/api/users", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRF-Token": dadosSessao.csrf_token
            },
            body: JSON.stringify({
                nome: nome,
                username: username,
                password: senha
            })
        });

        const resultado = await resposta.json();

        if (!resposta.ok) {
            mensagem.textContent = resultado.erro || "Não foi possível criar a conta.";
            return;
        }

        mensagem.textContent = resultado.mensagem;

        window.location.href = "/login?cadastro=ok";
    } catch (erro) {
        mensagem.textContent = "Não foi possível conectar ao servidor.";
    } finally {
        botao.disabled = false;
    }
}

campo("form-cadastro").addEventListener("submit", criarConta);
