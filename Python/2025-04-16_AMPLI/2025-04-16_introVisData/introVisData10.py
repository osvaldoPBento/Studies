# Introdução VISUALIZACAO DADOS 10 com PANDAS
# Extração e
# Transormação de arquivo csv
# (Load)Carregamento/Plotagem de gráficos
import pandas as pd

# Extração ----------------------------------------------------------------------------------------
csv_file = '/content/exportacao-etanol-hidratado-2012-2021-m3-jul21.csv'
df_etanol = pd.read_csv(csv_file, sep=';', encoding="utf8")

# Transormação ------------------------------------------------------------------------------------
# Apaga colunas que não usaremos
df_etanol.drop(columns=['PRODUTO', 'MOVIMENTO COMERCIAL', 'UNIDADE'], inplace=True)
# Substitui a vírgula por ponto em cada coluna
for mes in 'JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ TOTAL'.split():
    df_etanol[mes] = df_etanol[mes].str.replace(',', '.')
# Converte os valores para float
df_etanol = df_etanol.astype(float)
# Converte o ano para inteiro
df_etanol['ANO'] = df_etanol['ANO'].astype(int)

# (Load)Carregamento/Plotagem de gráficos ---------------------------------------------------------
df_etanol.plot(x='ANO',
               y='JAN',
               kind='bar',
               figsize=(10, 5),
               rot=0,
               fontsize=12,
               legend=False)

df_etanol.plot(x='ANO',
               y='JAN',
               kind='line',
               figsize=(10, 5),
               rot=0,
               fontsize=12,
               legend=False)
--------------------------------------------------------------------------------------------------------