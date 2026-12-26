# Bibilioteca PANDAS 2 - extraindo informação de uma 'SERIES'
import pandas as pd

series_dados = pd.Series([10.2, -1, None, 15, 23.4])

# Retorna uma tupla com o número de linhas
print('Quantidade de linhas = ', series_dados.shape)
# Retorna o tipo de dados, se for misto será object
print('Tipo de dados', series_dados.dtypes)
# Verifica se os valores são únicos (sem duplicações)
print('Os valores são únicos?', series_dados.is_unique)
# Verifica se existem valores nulos
print('Existem valores nulos?', series_dados.hasnans)
# Conta quantas valores existem (excluí os nulos)
print('Quantos valores existem?', series_dados.count()) 
# Extrai o menor valor da Series (nesse caso os dados precisam ser do mesmo tipo)
print('Qual o menor valor?', series_dados.min())
# Extrai o valor máximo, com a mesma condição do mínimo
print('Qual o maior valor?', series_dados.max())
# Extrai a média aritmética de uma Series numérica
print('Qual a média aritmética?', series_dados.mean())
# Extrai o desvio padrão de uma Series numérica
print('Qual o desvio padrão?', series_dados.std())
# Extrai a mediana de uma Series numérica
print('Qual a mediana?', series_dados.median())
# Exibe um resumo sobre os dados na Series
print('\nResumo:\n', series_dados.describe())
--------------------------------------------------------------------------------------------------------