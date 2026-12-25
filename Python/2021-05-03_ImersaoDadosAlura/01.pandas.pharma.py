import pandas as pd
#(pd sendo alias para chamar a biblioteca "importada")
url_dados = 'https://github.com/alura-cursos/imersaodados3/blob/main/dados/dados_experimentos.zip?raw=true'
#(salvando um arquivo .zip no objeto "url_dados")
dados = pd.read_csv(url_dados, compression = 'zip')
#(descompactar o objeto zipado no objeto "dados")
dados
#(após digitar "dados" aperte as teclas "Shift+Enter" para carregar na tela o conteudo/objeto "csv/dados")
dados.head()
#retorna exibicao 5 primeiras linhas da tabela "dados"
dados.shape
#retorna quantidade (linhas, tabela) da tabela "dados"
dados['tratamento']
#retorna todos os valores da coluna ['tratamento'] da tabela "dados"
dados['tratamento'].unique()
#retorna os valores unicos da coluna ['tratamento'] da tabela "dados"
dados['tratamento'].value_counts()
#retorna contagem dos valores unicos da coluna ['tratamento'] da tabela "dados"
dados['tratamento'].value_counts(normalize = true)
#retorna contagem dos valores da coluna ['tratamento'] em porcentagem parametrizada: "normalize = true"
dados['tratamento'].value_counts().plot.pie()
#retorna contagem dos valores da coluna ['tratamento'] em grafico pie(pizza): "...plot.pie()"
dados['tratamento'].value_counts().plot.bar()
#retorna contagem dos valores da coluna ['tratamento'] em grafico bar(barras): "...plot.bar()"
dados['g-0']>0
#retorna cada "True" ou "False" em cada linha da coluna ['g-0']
dados[dados['g-0']>0]
#(Filtro) Carrega na tela apenas as linhas da coluna em que o valor na coluna ['g-0'] seja maior que 0
dados_filtrados = dados[dados['g-0']>0]
#(guardando a visualização/mascara (linhas com valores maior que 0) em um novo objeto)