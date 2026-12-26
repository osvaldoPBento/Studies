# Criacao Banco de Dados com SQLite 01
# Criação da tabela
import sqlite3

conn = sqlite3.connect('aulaDB.db')
print(type(conn))

# criação de tabela com comando SQL:
ddl_create = """
CREATE TABLE fornecedor (
    id_fornecedor INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    nome_fornecedor TEXT NOT NULL,
    cnpj VARCHAR(18) NOT NULL,
    cidade TEXT, 
    estado VARCHAR(2) NOT NULL,
    cep VARCHAR(9) NOT NULL,
    data_cadastro DATE NOT NULL

);
"""

# objeto cursor:
cursor = conn.cursor()
cursor.execute(ddl_create) # chamando a funcao que cria a tabela
print(type(cursor))
print("Tabela criada!")
print("Descrição do cursor: ", cursor.description)
print("Linhas afetadas: ", cursor.rowcount)
cursor.close()
conn.close()
--------------------------------------------------------------------------------------------------------