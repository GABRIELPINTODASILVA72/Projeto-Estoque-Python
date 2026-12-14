import sqlite3

# conectando com o banco de dados ou criando um novo
conexao = sqlite3.connect("bancoEstoque.bd")

# criando um cursor
cursor = conexao.cursor()

# Escrevendo um comando SQL para criar uma tabela
comando_sql = """
CREATE TABLE IF NOT EXISTS estoque (
    estoque_id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(100) NOT NULL,
    preco VARCHAR(50) NOT NULL,
    qnt INT 
)
"""

# Execultando o comando SQL 
cursor.execute(comando_sql)

# salvando alteracoes no banco de dados
conexao.commit()

# fachando a conexao com o banco de dados
conexao.close()

print("banco de dados criado com sucesso")