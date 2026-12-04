import sqlite3
conexao = sqlite3.connect("cliente.db")
print("Banco de dados criado com sucesso")
cursor = conexao.cursor()
cursor.execute(
    """
    CREATE TABLE CLIENTE(
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        USUARIO TEXT NOT NULL,
        SENHA TEXT NOT NULL,
         
        );
        """
)

conexao.commit()
cursor.close()
conexao.close()
print("Tabela criada com sucesso!")

