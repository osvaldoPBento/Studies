# VideoAula D13-U3-A3 - 04 SQL 2 - sql em modulos
# Inicio do arquivo 'main.py'----------------------------------------------
import sqlite3

conector = sqlite3.connect("conta.db")
cursor = conector.cursor()
sql = """
    create table cadastro (codigo integer, nome text, idade integer)
    """
cursor.execute(sql)

sql = """
insert into cadastro (codigo, nome, idade) values (1284, 'Pedro Oliveira', 32)
"""
cursor.execute(sql)

sql = """
insert into cadastro (codigo, nome, idade) values (1309, 'Maria Lúcia Machado', 37)
"""
cursor.execute(sql)
conector.commit()
cursor.close()
conector.close()
print("Abra a pasta do programa e veja se o arquivo está lá")
print("Fim do programa")

# Inicio do arquivo 'SP3.py'----------------------------------------------
import sqlite3

conector = sqlite3.connect("conta.db")
cursor = conector.cursor()

sql = "select * from cadastro"
cursor.execute(sql)
dados = cursor.fetchall()

cursor.close()
conector.close()

for d in dados:
  print(d[0], d[1], d[2])

print("Encontrados {} registros".format(len(dados)))
--------------------------------------------------------------------------------------------------------