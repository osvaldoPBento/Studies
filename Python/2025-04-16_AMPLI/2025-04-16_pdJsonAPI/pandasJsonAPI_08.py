# Biblioteca PANDAS 8 Analises
# Teste simples
# Teste Maior igual que... com date
# Testes AND (&) OR (|)
# Exibindo as linhas em que a coluna [valor] tem valores menor que:
# Extraindo o primeiro dataframe do principal
# Extraindo o segundo dataframe do principal
# Exibindo o resultado da analise dos 3 data frames
# Salvando a consulta em um arquivo csv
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
df_selic.set_index(keys=[lista_novo_indice], inplace=True)
# Teste simples
teste = df_selic['valor'] < 0.01
print(teste[:5])
# Teste Maior igual que... com date
teste2 = df_selic['data'] >= pd.to_datetime('2020-01-01')
print(teste2[:5])
# Testes AND (&) OR (|)
teste3 = (df_selic['valor'] < 0.01) & (df_selic['data'] >= pd.to_datetime('2020-01-01'))
teste4 = (df_selic['valor'] < 0.01) | (df_selic['data'] >= pd.to_datetime('2020-01-01'))
print("Resultado do AND:\n")
print(teste3[:3])
print("Resultado do OR:\n")
print(teste4[:3])
# Exibindo as linhas em que a coluna [valor] tem valores menor que:
df_selic.loc[df_selic['valor'] < 0.01]
# Extraindo o primeiro dataframe do principal
data1 = pd.to_datetime('2020-01-01')
data2 = pd.to_datetime('2020-01-31')
filtro_janeiro_2020 = (df_selic['data'] >= data1) & (df_selic['data'] <= data2)
df_janeiro_2020 = df_selic.loc[filtro_janeiro_2020]
print(df_janeiro_2020.head())
# Extraindo o segundo dataframe do principal
data1 = pd.to_datetime('2019-01-01')
data2 = pd.to_datetime('2019-01-31')
filtro_janeiro_2019 = (df_selic['data'] >= data1) & (df_selic['data'] <= data2)
df_janeiro_2019 = df_selic.loc[filtro_janeiro_2019]
df_janeiro_2019.head()
# Exibindo o resultado da analise dos 3 data frames
print('Mínimo geral = ', df_selic['valor'].min())
print('Mínimo janeiro de 2019 = ', df_janeiro_2019['valor'].min())
print('Mínimo janeiro de 2020 = ',df_janeiro_2020['valor'].min(), '\n')
print('Máximo geral = ', df_selic['valor'].max())
print('Máximo janeiro de 2019 = ', df_janeiro_2019['valor'].max())
print('Máximo janeiro de 2020 = ',df_janeiro_2020['valor'].max(), '\n')
print('Média geral = ', df_selic['valor'].mean())
print('Média janeiro de 2019 = ', df_janeiro_2019['valor'].mean())
print('Média janeiro de 2020 = ',df_janeiro_2020['valor'].mean(), '\n')
# Salvando a consulta em um arquivo csv
df_selic.to_csv('dados_selic.csv')
--------------------------------------------------------------------------------------------------------