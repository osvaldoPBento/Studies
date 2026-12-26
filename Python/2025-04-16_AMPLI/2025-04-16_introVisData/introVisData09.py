# Introdução VISUALIZACAO DADOS 9 com PANDAS
# Extração e
# Transormação de arquivo csv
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
df_etanol.head(2)
--------------------------------------------------------------------------------------------------------