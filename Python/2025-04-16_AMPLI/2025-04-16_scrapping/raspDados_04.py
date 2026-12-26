# RASPAGEM DE DADOS Simples Com Bibilioteca PANDAS 1
import pandas as pd
from bs4 import BeautifulSoup
import requests

url = 'https://www.fdic.gov/bank/individual/failed/banklist.html'
# A "tabela" está em uma <div> mas mesmo extraindo todo o html não consegui seguir
dfs = pd.read_html(url) # Error tables not found
print(type(dfs))        # Error tables not found
print(len(dfs))         # Error tables not found

df_bancos = dfs[0]      # Error tables not found
print(df_bancos.shape)  # Error tables not found
print(df_bancos.dtypes) # Error tables not found
df_bancos.head()        # Error tables not found

# 'https://github.com/pandas-dev/pandas/issues/6393'
# 'https://stackoverflow.com/questions/75838074/scraping-with-pd-read-html-returning-valueerror-no-tables-found'
--------------------------------------------------------------------------------------------------------