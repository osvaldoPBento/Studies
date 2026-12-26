# API_do_IBGE_1 : Código_bruto
import requests

dados = requests.get('https://servicodados.ibge.gov.br/api/v2/cnae/classes').json() # resulta em uma lista de diconários
dados[0] # exibindo o primeiro registro de dados (primeiro dicionário da lista)
# print(dados[0]) # my chave de teste

# Quantidade distintas de atividades, basta saber o tamanho da lista.
qtde_atividades_distintas = len(dados)
# print(qtde_atividades_distintas) # my chave de teste

# Criar uma lista dos grupos de atividades, extraindo a descrição de cada registro
grupos = []
for registro in dados:
  grupos.append(registro['grupo']['descricao'])
grupos[:10]

# A partir da lista, podemos extrair a quantidade de grupos de atividades
qtde_grupos_distintos = len(set(grupos)) # o construtor set cria uma estrutura de dados removendo as duplicações.
# Resultado é uma lista de tuplas. Cria uma nova lista com o grupo e a quantidade de atividades pertencentes a ele
grupos_count = [(grupo, grupos.count(grupo)) for grupo in set(grupos)]
grupos_count[:5]
# Por conveniência, transformamos a lista em um dicionário
grupos_count = dict(grupos_count)
# A partir do dicionário vamos descobrir qual (ou quais) grupos possuem mais atividades
valor_maximo = max(grupos_count.values())
grupos_mais_atividades = [chave for (chave, valor) in grupos_count.items() if valor == valor_maximo]
print(len(grupos_mais_atividades))
--------------------------------------------------------------------------------------------------------