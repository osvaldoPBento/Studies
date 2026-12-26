# Bibilioteca PANDAS 1 - construindo 'SERIES'
import pandas as pd

# Cria uma 'SERIES' com o valor '5'
print(pd.Series(data=5))

# Cria uma 'SERIES' com uma lista de nomes
lista_nomes = 'Howar Ian Peter Jonah Kellie'.split()
print(pd.Series(lista_nomes))

# Cria uma 'SERIES' com um dicionário
dados = {'nome1' : 'Howard', 'nome2' : 'Ian', 'nome3' : 'Peter', 'nome4' : 'Jonah', 'nome1' : 'Kellie'}
print(pd.Series(dados))

# Construir uma 'SERIES' passando os dados e os rótulos.
# Sendo os Dados (lista_nomes) e os rótulos (cpfs)
cpfs = '111.111.111-11 222.222.222-22 333.333.333-33 444.444.444-44 555.555.555-55'.split()
print(pd.Series(lista_nomes, index=cpfs))

series_dados = pd.Series(lista_nomes, index=cpfs)
print(series_dados.loc['111.111.111-11'])
--------------------------------------------------------------------------------------------------------