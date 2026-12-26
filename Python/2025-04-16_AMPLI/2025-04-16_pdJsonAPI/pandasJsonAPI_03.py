# Biblioteca PANDAS 3 Manipulação de dados
import pandas as pd

df_selic = pd.read_json("https://api.bcb.gov.br/dados/serie/bcdata.sgs.11/dados?formato=json")

print(df_selic.info()) # exibe também o type class
print()
# Havendo duplicadas MANTER a ultima e sobreescrever na memória('inplace=True') 
df_selic.drop_duplicates(keep='last', inplace=True)
print(df_selic.info())
#print(df_selic) # Exibe 5 first rows and last 5 rows
--------------------------------------------------------------------------------------------------------