from database import conectar


def escapar_like(termo):
    return (
        termo.replace("\\", "\\\\")
        .replace("%", "\\%")
        .replace("_", "\\_")
    )


def buscar_usuarios(termo, limite=50):
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    try:
        sql = """
            SELECT id, nome, username
            FROM usuarios
            WHERE username LIKE %s OR nome LIKE %s
            ORDER BY username
            LIMIT %s
        """

        valor = f"%{escapar_like(termo)}%"
        cursor.execute(sql, (valor, valor, limite))

        return cursor.fetchall()

    finally:
        cursor.close()
        conexao.close()


def buscar_usuario_por_id(usuario_id):
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    try:
        sql = """
            SELECT id, nome, username
            FROM usuarios
            WHERE id = %s
        """

        cursor.execute(sql, (usuario_id,))

        return cursor.fetchone()

    finally:
        cursor.close()
        conexao.close()


def buscar_usuario_por_username(username):
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    try:
        sql = """
            SELECT id, nome, username, senha
            FROM usuarios
            WHERE username = %s
        """

        cursor.execute(sql, (username,))

        return cursor.fetchone()

    finally:
        cursor.close()
        conexao.close()


def inserir_usuario(nome, username, senha_hash):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        sql = """
            INSERT INTO usuarios (nome, username, senha)
            VALUES (%s, %s, %s)
        """

        cursor.execute(sql, (nome, username, senha_hash))

        usuario_id = cursor.lastrowid

        conexao.commit()

        return usuario_id

    except Exception:
        conexao.rollback()
        raise

    finally:
        cursor.close()
        conexao.close()
