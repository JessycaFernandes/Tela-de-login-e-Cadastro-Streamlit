
import sqlite3

def conectar_banco():
    conexao = sqlite3.connect("clientes.db")
    
    cursor = conexao.cursor()
    
    cursor.execute("PRAGMA table_info(Cliente)")
    colunas = [coluna[1] for coluna in cursor.fetchall()]

    if "usuario" not in colunas:
        cursor.execute(
            "ALTER TABLE Cliente ADD COLUMN usuario TEXT"
        )

    if "senha" not in colunas:
        cursor.execute(
            "ALTER TABLE Cliente ADD COLUMN senha TEXT"
        )
    return conexao


# INSERIR CLIENTE
def inserirDados(usuario, senha):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO CLIENTE (usuario, senha) VALUES (?, ?)",
        (usuario, senha)
    )

    conexao.commit()
    conexao.close()


# LISTAR CLIENTES
def listarDados():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM Cliente")
    dados = cursor.fetchall()

    conexao.close()
    return dados


# ALTERAR CLIENTE
def alterarDados(id, usuario, senha):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        """UPDATE Cliente
        SET usuario = ?, senha = ?
        WHERE ID = ?""",
        (usuario, senha, id)
    )

    conexao.commit()
    alterado = cursor.rowcount
    conexao.close()

    return alterado


# EXCLUIR CLIENTE
def excluirDados(id):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM Cliente WHERE ID = ?",
        (id,)
    )

    conexao.commit()
    excluido = cursor.rowcount
    conexao.close()

    return excluido