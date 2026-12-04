USE projeto2_miniblog;

INSERT INTO usuarios (nome, username, senha)
VALUES
('Ana Souza', 'ana', 'scrypt:32768:8:1$gCwBqkM1SwpR5TFV$1c93487a25a3dd123830aeabc01d82ce0bf28c9dea96db5b091b79f0cf5bfb0ad2140ee9ea06c249d6ab6dd65d81077901ed2155856b54b657c4b81102c78cfe'),
('Clara', 'clara', 'scrypt:32768:8:1$gCwBqkM1SwpR5TFV$1c93487a25a3dd123830aeabc01d82ce0bf28c9dea96db5b091b79f0cf5bfb0ad2140ee9ea06c249d6ab6dd65d81077901ed2155856b54b657c4b81102c78cfe');

INSERT INTO postagens (usuario_id, conteudo, data_criacao)
VALUES
((SELECT id FROM usuarios WHERE username = 'ana'), 'Bem-vindos ao nosso MiniBlog!', NOW()),
((SELECT id FROM usuarios WHERE username = 'clara'), 'Hoje comecei a estudar Flask e Python.', NOW()),
((SELECT id FROM usuarios WHERE username = 'ana'), 'O desenvolvimento web permite criar aplicações incríveis.', NOW()),
((SELECT id FROM usuarios WHERE username = 'clara'), 'Estou aprendendo a trabalhar com banco de dados MySQL.', NOW()),
((SELECT id FROM usuarios WHERE username = 'ana'), 'Python é uma linguagem muito versátil.', NOW()),
((SELECT id FROM usuarios WHERE username = 'clara'), 'Hoje implementei uma funcionalidade nova no projeto.', NOW()),
((SELECT id FROM usuarios WHERE username = 'ana'), 'A organização do código facilita a manutenção.', NOW()),
((SELECT id FROM usuarios WHERE username = 'clara'), 'O Flask facilita a criação de APIs REST.', NOW()),
((SELECT id FROM usuarios WHERE username = 'ana'), 'Estou testando a funcionalidade de pesquisa.', NOW()),
((SELECT id FROM usuarios WHERE username = 'clara'), 'O MySQL permite armazenar e relacionar informações.', NOW()),
((SELECT id FROM usuarios WHERE username = 'ana'), 'A paginação melhora a navegação entre publicações.', NOW()),
((SELECT id FROM usuarios WHERE username = 'clara'), 'Hoje revisei os conceitos de MVC.', NOW()),
((SELECT id FROM usuarios WHERE username = 'ana'), 'Testes automatizados ajudam a encontrar erros.', NOW()),
((SELECT id FROM usuarios WHERE username = 'clara'), 'A integração entre frontend e backend é essencial.', NOW()),
((SELECT id FROM usuarios WHERE username = 'ana'), 'Estou desenvolvendo novas funcionalidades para o MiniBlog.', NOW()),
((SELECT id FROM usuarios WHERE username = 'clara'), 'JavaScript permite atualizar a interface dinamicamente.', NOW()),
((SELECT id FROM usuarios WHERE username = 'ana'), 'A segurança das aplicações web é muito importante.', NOW()),
((SELECT id FROM usuarios WHERE username = 'clara'), 'Hoje estudei autenticação e sessões no Flask.', NOW()),
((SELECT id FROM usuarios WHERE username = 'ana'), 'A pesquisa de publicações está funcionando!', NOW()),
((SELECT id FROM usuarios WHERE username = 'clara'), 'Projeto MiniBlog finalizado com sucesso!', NOW());