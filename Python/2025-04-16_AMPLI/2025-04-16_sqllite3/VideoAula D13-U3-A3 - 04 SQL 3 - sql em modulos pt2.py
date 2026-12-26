# VideoAula D13-U3-A3 - 04 SQL 3 - sql em modulos pt2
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

# Inicio do arquivo 'SP4.py'----------------------------------------------
def ExcluirCliente(Cod):
  sql = "delete from cadastro where codigo = :param"
  cursor.execute(sql, {'param' : Cod})
  conector.commit()
  return print("Cliente {} Excluido".format(Cod))

conector = sqlite3.connect("conta.db")
cursor = conector.cursor()

ExcluirCliente(1309)
--------------------------------------------------------------------------------------------------------