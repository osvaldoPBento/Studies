# Biblioteca PANDAS 5 Manipulação de dados 'tipo data'
import pandas as pd
from datetime import date
from datetime import datetime as dt

df_selic = pd.read_json("https://api.bcb.gov.br/dados/serie/bcdata.sgs.11/dados?formato=json")

data_extracao = date.today()
df_selic['data_extracao'] = data_extracao
df_selic['responsavel'] = "Autora"

df_selic['data'] = pd.to_datetime(df_selic['data'], dayfirst=True)
df_selic['data_extracao'] = df_selic['data_extracao'].astype('datetime64[ns]')

print(df_selic.info())
print()
print(df_selic) # Exibe 5 first rows and last 5 rows
--------------------------------------------------------------------------------------------------------