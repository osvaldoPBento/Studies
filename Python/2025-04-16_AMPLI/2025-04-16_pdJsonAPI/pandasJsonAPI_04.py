# Biblioteca PANDAS 4 Manipulação de dados + Adição de Coluna
import pandas as pd
from datetime import date
from datetime import datetime as dt

df_selic = pd.read_json("https://api.bcb.gov.br/dados/serie/bcdata.sgs.11/dados?formato=json")

data_extracao = date.today()
df_selic['data_extracao'] = data_extracao
df_selic['responsavel'] = "Autora"

print(df_selic.info())
print()
print(df_selic) # Exibe 5 first rows and last 5 rows
--------------------------------------------------------------------------------------------------------