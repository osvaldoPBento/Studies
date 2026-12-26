# Biblioteca PANDAS 6 Manipulação de dados
# Transformar MAIUSCULAS
# Classificar maior / menor
# Resetar o indice da linhas
# Criando indice personalizado
import pandas as pd
from datetime import date
from datetime import datetime as dt

df_selic = pd.read_json("https://api.bcb.gov.br/dados/serie/bcdata.sgs.11/dados?formato=json")
data_extracao = date.today()
df_selic['data_extracao'] = data_extracao
df_selic['responsavel'] = "Autora"
df_selic['data'] = pd.to_datetime(df_selic['data'], dayfirst=True)
df_selic['data_extracao'] = df_selic['data_extracao'].astype('datetime64[ns]')

# Transformar MAISCULAS
df_selic['responsavel'] = df_selic['responsavel'].str.upper()
# Classificar maior / menor
df_selic.sort_values(by='data', ascending=False, inplace=True)
# Resetar o indice da linhas
df_selic.reset_index(drop=True, inplace=True)
# Criando indice personalizado
lista_novo_indice = [f'selic_{indice}' for indice in df_selic.index]
print(lista_novo_indice[:5])
df_selic.set_index(keys=[lista_novo_indice], inplace=True)
# Descobrir qual o índice do menor e do maior de uma Series
print(df_selic['valor'].idxmin())
print(df_selic['valor'].idxmax())

print(df_selic.info())
print()
print(df_selic) # Exibe 5 first rows and last 5 rows
--------------------------------------------------------------------------------------------------------