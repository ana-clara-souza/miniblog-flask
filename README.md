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

Python 3.12 ou superior, Flask, MySQL, mysql-connector-python, python-dotenv, Werkzeug, HTML, CSS e JavaScript (Fetch API). As versões das dependências estão em `requirements.txt`.

## Arquitetura e organização

O projeto utiliza MVC: os Models acessam o MySQL, os Controllers concentram as regras de negócio, as rotas recebem requisições e retornam JSON, e as Views (templates HTML, CSS e JavaScript) apresentam os dados no navegador.

```text
miniblog-flask/
├── app.py
├── config.py
├── database.py
├── database/
│   ├── schema.sql
│   └── popular-banco.sql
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
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── posts.js
│       ├── auth.js
│       ├── users.js
│       └── profile.js
├── requirements.txt
├── .gitignore
└── README.md
```

O navegador envia requisições HTTP à API; as rotas acionam os Controllers, que utilizam os Models para consultar ou alterar o banco de dados.

Relação entre as páginas e os arquivos estáticos:

| Template | CSS | JavaScript |
| --- | --- | --- |
| `index.html` | `css/style.css` | `js/posts.js` |
| `login.html` | `css/style.css` | `js/auth.js` |
| `users.html` | `css/style.css` | `js/users.js` |
| `profile.html` | `css/style.css` | `js/profile.js` |

Os templates referenciam os arquivos com `url_for('static', filename='css/style.css')` e `url_for('static', filename='js/<arquivo>.js')`.

## Instalação e execução (Windows — CMD)

Pré-requisitos: Python 3.12 ou superior, Git e MySQL Server instalado e em execução. O MySQL Workbench pode ser utilizado para executar os scripts SQL.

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

### Popular o banco com dados de demonstração

O sistema não oferece cadastro público. Para testar a aplicação, execute o arquivo `database/popular-banco.sql` no MySQL Workbench depois de executar o `schema.sql`. Ele cria dois usuários de demonstração e 20 postagens, o que permite testar a paginação padrão (10 postagens por página).

| Username | Senha |
| --- | --- |
| `ana` | `teste123` |
| `clara` | `teste123` |

As senhas são armazenadas como hash gerado pelo Werkzeug, nunca em texto puro. Use essas contas apenas em ambiente local de demonstração.

Para criar outro usuário, gere o hash da senha:

```cmd
python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('SUA_SENHA'))"
```

E insira no banco com o hash completo no lugar do marcador:

```sql
USE projeto2_miniblog;
INSERT INTO usuarios (nome, username, senha)
VALUES ('Nome', 'username', 'COLE_O_HASH_COMPLETO_AQUI');
```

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
- Cookies HttpOnly e SameSite=Lax; para uso em produção com HTTPS, configurar Secure e desativar o debug.
- Validação CSRF no login, logout e publicação.
- Autorização no servidor e validação de campos.
- Exibição do conteúdo das postagens como texto no feed, evitando interpretação como HTML.

## Divisão de responsabilidades

- **Ana:** responsável pelo módulo de postagens.
- **Clara:** responsável pelo módulo de usuários.
