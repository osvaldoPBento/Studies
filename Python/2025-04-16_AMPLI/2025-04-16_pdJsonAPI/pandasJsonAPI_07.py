# Biblioteca PANDAS 7 Extração de informações
# 'Filtrando' o indice = 'selic_0'
# Filtrando os itens de uma lista
# Fatiamento de um intervalo
# Recuperar o indice + valor de 3 itens informados
# Recuperar o indice + valor + data_extracao de 3 itens informados
# Filtrando as 5 primeiras linhas
import pandas as pd
from datetime import date
from datetime import datetime as dt

df_selic = pd.read_json("https://api.bcb.gov.br/dados/serie/bcdata.sgs.11/dados?formato=json")
data_extracao = date.today()
df_selic['data_extracao'] = data_extracao
df_selic['responsavel'] = "Autora"
df_selic['data'] = pd.to_datetime(df_selic['data'], dayfirst=True)
df_selic['data_extracao'] = df_selic['data_extracao'].astype('datetime64[ns]')
df_selic['responsavel'] = df_selic['responsavel'].str.upper()
df_selic.sort_values(by='data', ascending=False, inplace=True)
df_selic.reset_index(drop=True, inplace=True)
lista_novo_indice = [f'selic_{indice}' for indice in df_selic.index]
print(lista_novo_indice[:5])
df_selic.set_index(keys=[lista_novo_indice], inplace=True)
print(df_selic['valor'].idxmin())
print(df_selic['valor'].idxmax())
# 'Filtrando' o indice = 'selic_0'
print(df_selic.loc['selic_0'])
# Filtrando os itens de uma lista
df_selic.loc[['selic_0', 'selic_4', 'selic_200']]
# Fatiamento de um intervalo
df_selic.loc[:'selic_5']
# Recuperar o valor de  3 itens informados
df_selic.loc[['selic_0', 'selic_4', 'selic_200'], 'valor']
# Recuperar o indice + valor + data_extracao de 3 itens informados
df_selic.loc[['selic_0', 'selic_4', 'selic_200'], ['valor', 'data_extracao']]
# Filtrando as 5 primeiras linhas
df_selic.iloc[:5]

print(df_selic.info())
print()
print(df_selic) # Exibe 5 first rows and last 5 rows
--------------------------------------------------------------------------------------------------------