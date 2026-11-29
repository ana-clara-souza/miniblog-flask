# MiniBlog Flask

Projeto acadêmico de Programação Web Back-End — Projetos 1 e 2, sob orientação do professor Willian Massami Watanabe. Desenvolvido por Ana e Clara.

O MiniBlog é uma aplicação de microblogging que permite consultar e pesquisar postagens e usuários, visualizar perfis e publicar mensagens de até 280 caracteres mediante autenticação. A interface consome uma API JSON desenvolvida em Flask, com persistência em MySQL.

## Funcionalidades

- Feed público ordenado pelas postagens mais recentes.
- Pesquisa de postagens por texto e paginação dos resultados.
- Busca de usuários por nome ou username e visualização de perfis e publicações.
- Login, logout e consulta do estado da sessão.
- Publicação restrita a usuários autenticados, com validação de conteúdo e token CSRF.
- Mensagens de erro e códigos de resposta HTTP.

## Tecnologias

Python 3.12, Flask, MySQL, mysql-connector-python, python-dotenv, Werkzeug, HTML, CSS, JavaScript (Fetch API) e unittest. As versões das dependências estão em `requirements.txt`.

## Arquitetura e organização

O projeto utiliza MVC: os Models acessam o MySQL, os Controllers concentram regras de negócio, as rotas recebem requisições e retornam JSON, e as Views apresentam os dados no navegador.

```text
miniblog-flask/
├── app.py
├── config.py
├── database.py
├── database/
│   └── schema.sql
├── models/
│   ├── postagem.py
│   └── usuario.py
├── controllers/
│   ├── postagem_controller.py
│   ├── usuario_controller.py
│   └── auth_controller.py
├── routes/
│   ├── postagem_routes.py
│   ├── usuario_routes.py
│   └── auth_routes.py
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── users.html
│   └── profile.html
├── static/
│   ├── style.css
│   ├── auth.js
│   ├── users.js
│   ├── profile.js
│   ├── css/style.css
│   └── js/posts.js
├── tests/test_postagens.py
├── requirements.txt
├── .gitignore
└── README.md
```

A árvore destaca os arquivos utilizados pelas páginas atuais. O navegador envia requisições HTTP à API; as rotas acionam os Controllers, que utilizam os Models para consultar ou alterar o banco de dados.

## Instalação e execução (Windows — CMD)

Pré-requisitos: Python 3.12, Git e MySQL Server instalado e em execução. MySQL Workbench pode ser utilizado para executar os scripts SQL.

```cmd
git clone https://github.com/ana-clara-souza/miniblog-flask.git
cd miniblog-flask
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```

### Configurar o banco

Execute todo o arquivo `database/schema.sql` no MySQL Workbench. Ele cria o banco `projeto2_miniblog` e as tabelas `usuarios` e `postagens`. Cada postagem está associada a um usuário por chave estrangeira.

### Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto com os valores do seu ambiente:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=SUA_SENHA_MYSQL
DB_NAME=projeto2_miniblog
SECRET_KEY=SUA_CHAVE_SECRETA
```

Gere uma chave secreta local:

```cmd
python -c "import secrets; print(secrets.token_hex(32))"
```

Substitua `SUA_CHAVE_SECRETA` pelo resultado. Não envie o `.env` ao GitHub. A conexão atual usa a porta padrão do MySQL (3306).

### Criar usuário de demonstração

O sistema não oferece cadastro público. Para criar uma conta local de demonstração, gere o hash da senha (nunca armazene a senha em texto puro):

```cmd
python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('Teste123'))"
```

No Workbench, substitua o marcador abaixo pelo hash completo gerado e execute em um banco de teste, caso o username ainda não exista:

```sql
USE projeto2_miniblog;
INSERT INTO usuarios (nome, username, senha)
VALUES ('Ana', 'ana', 'COLE_O_HASH_COMPLETO_AQUI');
```

O usuário local será `ana`, com a senha de demonstração `Teste123`. Utilize uma senha própria fora do ambiente de demonstração. Crie outros usuários da mesma forma, gerando hashes individuais. Para demonstrar a paginação padrão, cadastre mais de dez postagens pela interface.

### Iniciar o servidor

```cmd
python app.py
```

Acesse <http://127.0.0.1:5000/>. O modo debug está habilitado no código atual e é destinado exclusivamente ao desenvolvimento local.

## Interface

| Página | Finalidade |
| --- | --- |
| `/` | Feed, busca, paginação e publicação |
| `/login` | Login |
| `/users` | Busca de usuários |
| `/profile/<id>` | Perfil e publicações do usuário |

## Rotas da API JSON

| Método | Rota | Finalidade |
| --- | --- | --- |
| GET | `/api/health` | Verificar resposta do servidor |
| GET | `/api/posts` | Listar postagens |
| GET | `/api/posts/search/<termo>` | Buscar postagens por texto |
| POST | `/api/posts` | Criar postagem autenticada |
| GET | `/api/users/search/<termo>` | Buscar usuários |
| GET | `/api/users/<id>` | Consultar perfil |
| GET | `/api/users/<id>/posts` | Consultar publicações de um usuário |
| GET | `/api/session` | Consultar autenticação e obter token CSRF |
| POST | `/api/session` | Realizar login |
| DELETE | `/api/session` | Realizar logout |

A rota `/postagens` também aceita GET e POST como alternativa a `/api/posts`.

### Consulta e paginação

Exemplos: `/api/posts?page=1&limit=5` e `/api/posts/search/Flask?page=1&limit=10`.

`page` tem valor padrão 1 (intervalo de 1 a 1.000.000); `limit` tem valor padrão 10 (intervalo de 1 a 100). A resposta de listagem contém `postagens`, `pagina`, `limite`, `total` e `total_paginas`. A busca textual utiliza a mesma paginação. Os resultados são ordenados por data e ID em ordem decrescente.

### Autenticação e publicação

O cliente consulta `GET /api/session` para obter o token CSRF. Para o login, envia JSON contendo `username` e `password` a `POST /api/session`, junto do cabeçalho `X-CSRF-Token` e do cookie da sessão. Após o login, utiliza o token atualizado para publicar ou sair.

Corpo JSON para `POST /api/posts`:

```json
{"conteudo": "Minha primeira postagem!"}
```

A autoria é obtida da sessão no servidor, não do corpo JSON. O conteúdo precisa ser texto não vazio, com até 280 caracteres após remover espaços das extremidades.

### Códigos HTTP

| Código | Significado |
| --- | --- |
| 200 | Consulta, login ou logout bem-sucedido |
| 201 | Postagem criada |
| 400 | Entrada ou paginação inválida |
| 401 | Ausência de autenticação ou credenciais inválidas |
| 403 | Token CSRF ausente ou inválido |
| 404 | Usuário não encontrado |
| 500 | Erro interno (as rotas de postagens tratam erros do MySQL em JSON) |

## Segurança

- Consultas SQL parametrizadas.
- Verificação de senhas por hash com Werkzeug.
- Sessão Flask com chave secreta configurada via ambiente.
- Cookies HttpOnly e SameSite=Lax; para uso em produção com HTTPS, configurar Secure e desativar debug.
- Validação CSRF no login, logout e publicação.
- Autorização no servidor e validação de campos.
- Exibição do conteúdo das postagens como texto no feed, evitando interpretação como HTML.

## Testes

Com o ambiente virtual ativado, execute:

```cmd
python -m unittest discover -s tests -v
```

O arquivo `tests/test_postagens.py` contém sete testes automatizados: listagem, busca, paginação inválida, publicação sem login, publicação sem CSRF, conteúdo inválido e publicação válida (incluindo verificação da autoria pela sessão). Os testes simulam o acesso ao Model quando necessário; não substituem os testes de integração com MySQL.

Para os testes manuais, verificar login, logout, busca de usuários, perfis, publicação, pesquisa textual, paginação e bloqueio de publicação sem autenticação.

## Divisão de responsabilidades

| Integrante | Projeto 1 | Projeto 2 |
| --- | --- | --- |
| Ana | Feed, busca e paginação de postagens | Inserção, autorização de escrita, validação, frontend e testes de postagens |
| Clara | Busca de usuários, perfis e publicações por usuário | Login, logout, sessão e proteção CSRF |

Configuração do ambiente, banco de dados e integração são atividades compartilhadas.
