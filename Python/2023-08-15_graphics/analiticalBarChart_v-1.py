#(projectBet)
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

c = (df.shape[0]) # = "dfBallPercentDistribEvol.csv"
actualConc = str(c)

fig, ax = plt.subplots(figsize=(20, 9),dpi=150)
ax.set(xlabel='Contagem',ylabel='Combination',title='Contagem da Frequencia de Combinações(C '+ actualConc +')')
ax.grid(color='grey')
# Definying X & Y axis' contents froma data frame 'classificado'
x = classificado['Combination']
y = classificado['Contagem']
# Create a bar plot
plt.bar(x, y)
# Rotate the tick labels on the x-axis by 90 degrees
plt.xticks(rotation=90)
#set y-axis ticks (step size)
plt.yticks(np.arange(min(y), max(y)+0, 9))

# SHOW IN THE EDITOR
plt.show()

# SAVING AS...
# plt.savefig('contagem.pdf', bbox_inches='tight') # .pdf
# plt.savefig('contagem', bbox_inches='tight') # .PNG DEFAULT