# Introdução VISUALIZACAO DADOS 8 com PANDAS
# grafico TIPO PIZZA
import pandas as pd

dados = {
    'turma':['A', 'B', 'C'],
    'qtde_alunos':[33, 50, 45]
    }

df = pd.DataFrame(dados)
df.set_index('turma').plot(y='qtde_alunos', kind='pie')
--------------------------------------------------------------------------------------------------------