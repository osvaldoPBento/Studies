#biblioteca pandas
#comandos:
dados_resultados.info()
#exibe informações da tabela
contagem_moa = dados_resultados.select_dtypes('int64').sum().sort_values(ascending=False)
contagem_moa
#Filtrando com ".select"; processa a soma das linhas em que o valor é igual 1 nas colunas da tabela "dados_resultados"; desligando a ordem crescente "ascending=False"
#Retorna o objeto "contagem_moa"
contagem_moa = dados_resultados.drop('id', axis=1).sum().sort_values(ascending=False)
contagem_moa
#Filtrando com ".drop" (exclui) a coluna 'id' e indica apenas colunas "axis=1"; processa a soma das linhas em que o valor é igual 1 nas colunas da tabela "dados_resultados"; desligando a ordem crescente "ascending=False"
#Retorna o objeto "contagem_moa"
dados-resultados['ativo_moa'] = (dados_resultados['n_moa'] != 0)
#Cria uma nova coluna 'ativo_moa' na tabela "dados-resultados" com os resultado da expressão "... != 0"
dados_combinados = pd.merge(dados, dados_resultados[['id', 'n-moa','ativo_moa']],  on='id')
#Objeto "dados_combinados" recebe a mescla/Merge de duas tabelas; lista de quais colunas exibir "['id', 'n-moa','ativo_moa']"; mesclar pela/na coluna " on='id' "