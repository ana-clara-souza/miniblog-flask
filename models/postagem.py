from database import conectar

def listar_postagens_por_usuario(usuario_id):
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    try:
        sql = """
            SELECT
                postagens.id,
                postagens.conteudo,
                postagens.data_criacao,
                usuarios.username,
                usuarios.nome
            FROM postagens
            INNER JOIN usuarios
            ON postagens.usuario_id = usuarios.id
            WHERE usuarios.id = %s
            ORDER BY postagens.data_criacao DESC,
                     postagens.id DESC
        """

        cursor.execute(sql, (usuario_id,))

        return cursor.fetchall()

    finally:
        cursor.close()
        conexao.close()


def listar_postagens(pagina=1, limite=10, termo=None):
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    try:
        filtro = ""
        parametros = ()

        if termo is not None:
            filtro = """
                WHERE INSTR(
                    LOWER(postagens.conteudo), LOWER(%s)
                ) > 0
            """

            parametros = (termo,)

        sql_total = """
            SELECT COUNT(*) AS total
            FROM postagens
        """ + filtro

        cursor.execute(sql_total, parametros)

        total = cursor.fetchone()["total"]

        offset = (pagina - 1) * limite

        sql = """
            SELECT
                postagens.id,
                postagens.conteudo,
                postagens.data_criacao,
                postagens.usuario_id,
                usuarios.username,
                usuarios.nome
            FROM postagens
            INNER JOIN usuarios
            ON postagens.usuario_id = usuarios.id
        """ + filtro + """
            ORDER BY postagens.data_criacao DESC,
                     postagens.id DESC
            LIMIT %s OFFSET %s
        """

        cursor.execute(
            sql,
            parametros + (limite, offset)
        )

        postagens = cursor.fetchall()

        return postagens, total

    finally:
        cursor.close()
        conexao.close()

def cadastrar_postagem(conteudo, usuario_id):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        sql = """
            INSERT INTO postagens (
                conteudo,
                usuario_id
            )
            VALUES (%s, %s)
        """

        cursor.execute(sql, (conteudo, usuario_id))

        postagem_id = cursor.lastrowid

        conexao.commit()

        return postagem_id

    except Exception:
        conexao.rollback()
        raise

    finally:
        cursor.close()
        conexao.close()