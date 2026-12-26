# Criacao Banco de Dados com SQLite 6
# Criação de tabela
# Inserção dados linha a linha
# Inserção dados multiplas linhas de uma unica vez (com lista de tuplas)
# Atualização de dados
# Exclusão de dados
# Lista as tabelas do banco de dados
# Captura a DDL usada para criar a tabela

import sqlite3

conn = sqlite3.connect('aulaDB.db')
print(type(conn))

# Criação de tabela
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

# Inserção dados linha a linha
cursor.execute("""
INSERT INTO fornecedor (nome_fornecedor, cnpj, cidade, estado, cep, data_cadastro)
VALUES ('Empresa A', '11.111.111/1111-11', 'São Paulo', 'SP', '11111-111', '2020-01-01')
""")
cursor.execute("""
INSERT INTO fornecedor (nome_fornecedor, cnpj, cidade, estado, cep, data_cadastro)
VALUES ('Empresa B', '22.222.222/2222-22', 'Rio de Janeiro', 'RJ', '22222-222', '2020-01-01')
""")
cursor.execute("""
INSERT INTO fornecedor (nome_fornecedor, cnpj, cidade, estado, cep, data_cadastro)
VALUES ('Empresa C', '33.333.333/3333-33', 'Curitiba', 'PR', '33333-333', '2020-01-01')
""")
conn.commit()
print("Dados inseridos!")
print("Linhas afetadas: ", cursor.rowcount)

# Inserção dados multiplas linhas de uma unica vez (com lista de tuplas)
dados = [
    ('Empresa D', '44.444.444/4444-44', 'São Paulo', 'SP', '44444-444', '2020-01-01'),
    ('Empresa E', '55.555.555/5555-55', 'São Paulo', 'SP', '55555-555', '2020-01-01'),
    ('Empresa F', '66.666.666/6666-66', 'São Paulo', 'SP', '66666-666', '2020-01-01')
]
cursor.executemany("""
INSERT INTO fornecedor (nome_fornecedor, cnpj, cidade, estado, cep, data_cadastro)
VALUES (?, ?, ?, ?, ?, ?)""", dados)
conn.commit()
print("Dados inseridos!")
print("Descrição do cursor: ", cursor.description)
print("Linhas afetadas: ", cursor.rowcount)

# Atualização de dados
cursor.execute("UPDATE fornecedor SET cidade = 'Campinas' WHERE id_fornecedor = 5")
conn.commit()
cursor.execute("SELECT * FROM fornecedor") # Visualizando (via console) a tabela
for linha in cursor.fetchall():
    print(linha)

# Exclusão de dados
cursor.execute("DELETE FROM fornecedor WHERE id_fornecedor = 2")
conn.commit()
cursor.execute("SELECT * FROM fornecedor")
for linha in cursor.fetchall():
    print(linha)

# Lista as tabelas do banco de dados
cursor.execute("""SELECT name FROM sqlite_master WHERE type='table' ORDER BY name""")
print('Tabelas:')
for tabela in cursor.fetchall():
    print(tabela)

# Captura a DDL usada para criar a tabela
tabela = 'fornecedor'
cursor.execute(f"""SELECT sql FROM sqlite_master WHERE type='table' AND name='{tabela}'""")
print(f'\nDDL da tabela {tabela}:')
for schema in cursor.fetchall():
    print("%s" % (schema))

cursor.close() # Fechando a instancia do objeto
conn.close() # Fechando a conexão como banco
--------------------------------------------------------------------------------------------------------