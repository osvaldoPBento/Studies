# Bibilioteca PANDAS 5 - InformaçõesDde um DataFrame
import pandas as pd

dados = {
  'nomes': 'Howard Ian Peter Jonah Kellie'.split(),
  'cpfs' : '111.111.111-11 222.222.222-22 333.333.333-33 444.444.444-44 555.555.555-55'.split(),
  'emails' : 'risus.varius@dictumPhasellusin.ca Nunc@vulputate.ca fames.ac.turpis@cursusa.org non@felisullamcorper.org eget.dictum.placerat@necluctus.co.uk'.split(),
  'idades' : [32, 22, 25, 29, 38]
}

df_dados = pd.DataFrame(dados)
print('\nInformações do DataFrame:\n')
# Apresenta informações sobre a estrutura do DF
print(df_dados.info())
# Retorna uma tupla com o número de linhas e colunas
print('\nQuantidade de linhas e colunas = ', df_dados.shape)
# Retorna o tipo de dados, para cada coluna, se for misto será object
print('\nTipo de dados:\n', df_dados.dtypes)
# Extrai o menor de cada coluna
print('\nQual o menor valor de cada coluna?\n', df_dados.min())
# Extrai o valor máximo e cada coluna 
print('\nQual o maior valor?\n', df_dados.max())
# Extrai a média aritmética da coluna 'idades'
print('\nQual a média aritmética da coluna "idades" ?\n', df_dados['idades'].mean())
# Extrai o desvio padrão da coluna 'idades'
print('\nQual o desvio padrão da coluna "idades" ?\n', df_dados['idades'].std())
# Extrai a mediana da coluna 'idades'
print('\nQual a mediana da coluna "idades" ?\n', df_dados['idades'].median())
# Exibe um resumo
print('\nResumo:\n', df_dados.describe())
# Exibe os 5 primeiros registros do DataFrame
df_dados.head()
--------------------------------------------------------------------------------------------------------