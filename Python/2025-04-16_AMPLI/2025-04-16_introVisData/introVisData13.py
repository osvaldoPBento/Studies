# Introdução VISUALIZACAO DADOS 13 com SEABORN + MATPLOTLIB.PLYPLOT
# Construindo uma imagem e ...
# ... Plotando 3 estimativas
import seaborn as sns
import matplotlib.pyplot as plt

# Configurando o visual do gráfico. Leia mais em https://seaborn.pydata.org/generated/seaborn.set.html#seaborn.set
sns.set(style="whitegrid") # opções: darkgrid, whitegrid, dark, white, ticks
df_tips = sns.load_dataset('tips')

# Construindo uma imagem ...
fig, ax = plt.subplots(1, 3, figsize=(15, 5))
# ... Plotando 3 estimativas
sns.barplot(data=df_tips, x='sex', y='total_bill', ax=ax[0]) # MÉDIA
sns.barplot(data=df_tips, x='sex', y='total_bill', ax=ax[1], estimator=sum) #SOMA
sns.barplot(data=df_tips, x='sex', y='total_bill', ax=ax[2], estimator=len) # TAMANHO
--------------------------------------------------------------------------------------------------------