# Introdução VISUALIZACAO DADOS 14 com SEABORN + MATPLOTLIB.PLYPLOT
# Configurar tamanho da imagem
# Criar gráfico
# Configurar rótulos da imagem
import seaborn as sns
import matplotlib.pyplot as plt

# Configurando o visual do gráfico. Leia mais em https://seaborn.pydata.org/generated/seaborn.set.html#seaborn.set
sns.set(style="whitegrid") # opções: darkgrid, whitegrid, dark, white, ticks
df_tips = sns.load_dataset('tips')

# Configurar tamanho da imagem:
plt.figure(figsize=(10, 5))
# Criar gráfico:
ax = sns.barplot(x="day", y="total_bill", data=df_tips)
# Configurar rótulos da imagem :
ax.axes.set_title("Venda média diária", fontsize=14)
ax.set_xlabel("Dia", fontsize=14)
ax.set_ylabel("Venda média ", fontsize=14)
ax.tick_params(labelsize=14)
--------------------------------------------------------------------------------------------------------