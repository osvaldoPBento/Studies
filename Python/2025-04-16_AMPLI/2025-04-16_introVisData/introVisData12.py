# Introdução VISUALIZACAO DADOS 12 com SEABORN
# Visualizar dados sobre as figuras
import seaborn as sns

# Configurando o visual do gráfico. Leia mais em https://seaborn.pydata.org/generated/seaborn.set.html#seaborn.set
sns.set(style="whitegrid") # opções: darkgrid, whitegrid, dark, white, ticks
df_tips = sns.load_dataset('tips')
# Visualizar dados sobre as figuras
print(df_tips.info())
df_tips.head()
--------------------------------------------------------------------------------------------------------