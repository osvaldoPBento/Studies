# Introdução VISUALIZACAO DADOS 15 com SEABORN + MATPLOTLIB.PLYPLOT
# Criar gráfico de dispersão : 
import seaborn as sns
import matplotlib.pyplot as plt

# Configurando o visual do gráfico. Leia mais em https://seaborn.pydata.org/generated/seaborn.set.html#seaborn.set
sns.set(style="whitegrid") # opções: darkgrid, whitegrid, dark, white, ticks
df_tips = sns.load_dataset('tips')

# Criar gráfico de dispersão :
plt.figure(figsize=(10, 5))
sns.scatterplot(data=df_tips, x="total_bill", y="tip")
--------------------------------------------------------------------------------------------------------