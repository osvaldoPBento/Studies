# Introdução VISUALIZACAO DADOS 20 com SEABORN + MATPLOTLIB.PLYPLOT + PANDAS
# Seleção e tratamento do DataSet
# Visualizações iniciais
# Criando novo DataSet atraves de filtro
# Plotando ...
# ... Usando DataSet criado atraves de filtro

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#  Seleção e tratamento do DataSet : ----------------------------------------------------------------------------------
csv_file = '/content/satelites_operando_comercialmente.csv'
# csv_file from 'https://informacoes.anatel.gov.br/paineis/espectro-e-orbita/satelites-em-operacao-comercial-no-brasil'
df_satelites = pd.read_csv(csv_file, sep=';') 
df_satelites.drop_duplicates(inplace=True)
df_satelites.reset_index(drop=True, inplace=True)
# Visualizações iniciais : --------------------------------------------------------------------------------------------
#print(df_satelites.info())
#df_satelites.head()

# Criando novo DataSet atraves de filtro : ----------------------------------------------------------------------------
# Quantos satétiles cada operadora estrangeira possui operando?
df_satelites_estrangeiros = df_satelites.loc[df_satelites['Tipo de Direito'] == 'Estrangeiro'] # De: 'Direito' Para: 'Tipo de Direito'

# Plotando ... : ------------------------------------------------------------------------------------------------------
plt.figure(figsize=(15,5))
plt.xticks(rotation=90)
plt.tick_params(labelsize=12)

# ... Usando DataSet criado atraves de filtro : -----------------------------------------------------------------------
sns.countplot(data=df_satelites_estrangeiros, x='Operadora comercial') # De: 'Operadora Comercial' Para: 'Operadora comercial'
--------------------------------------------------------------------------------------------------------