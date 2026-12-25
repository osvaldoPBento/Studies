#biblioteca numpy
#comandos:
pd.crosstab(dados['dose'], dados['tempo'])
#retorna um tabela de frequencia (linhas 'dose', colunas 'tempo')
pd.crosstab([dados['dose'], dados['tempo']], dados['tratamento'])
#retorna um tabela de frequencia (linhas 'dose'e 'tempo', coluna 'tratamento')
pd.crosstab([dados['dose'], dados['tempo']], dados['tratamento'], normalize='index')
#(normalize='index') retorna os valores das colunas 'com_controle', 'com_droga' normalizados (a soma das duas colunas sendo 1 (100%))
pd.crosstab([dados['dose'], dados['tempo']], dados['tratamento'], values=dados['g-0'], aggfunc='mean')
#retorna a média dos resultados do gene 0 ('g-0')
dados[['g-0','g-3']]
sns.scatterplot(x='g-0', y='g-3', data=dados)
#retorna um grafico scatter usando as colunas 'g-0' e 'g-3' como coordenadas cartesianas
sna.lmplot(data=dados, x='g-0', y'g-8', line_kws{'color': 'red'})
#parametro(line_kws{'color': 'red'}) acrescenta uma linha vermelha no comando mais acima
sna.lmplot(data=dados, x='g-0', y'g-8', line_kws{'color': 'red'}, col='tratamento')
#parametro(...col='tratamento') retorna 2 imagens comparando os dois tipos de tratamento
dados.loc[:,'g-0':'g-711'].corr()
#retorna os valores dos niveis de correlacao entre cada elemento das colunas informadas
import numpy as np
# Compute the correlation matrix
corr = dados.loc[:,'g-0':'g-50'].corr()

# Generate a mask for the upper triangle
mask = np.triu(np.ones_like(corr, dtype=bool))

# Set up the matplotlib figure
f, ax = plt.subplots(figsize=(11, 9))

# Generate a custom diverging colormap
cmap = sns.diverging_palette(230, 20, as_cmap=True)

# Draw the heatmap with the mask and correct aspect ratio
sns.heatmap(corr, mask=mask, cmap=cmap, center=0,
square=True, linewidths=.5, cbar_kws={"shrink": .5})
#(https://seaborn.pydata.org/examples/many_pairwise_correlations.html)
#trecho de código adquirido no siate do seaborn e sem o parametro "vmax=.3"
#Retorna um mapa-calor da correlação das colunas informadas