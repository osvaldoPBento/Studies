# Introdução VISUALIZACAO DADOS 3 com NUMPY, MATPLOTLIB
# Figura sem eixo como variável :
import numpy as np
from matplotlib import pyplot as plt

x = range(5)
x = np.array(x) # temos que converter para um array numpy, senão o plot não consegue fazer operações.
fig = plt.subplots(figsize=(12, 5)) # Cria figura sem eixo
plt.subplot(121) # Adiciona um grid de subplots a figura: 1 linha, 2 colunas - Figura 1           
plt.plot(x, x, label='eq_1')
plt.plot(x, x**2, label='eq_2')
plt.plot(x, x**3, label='eq_3')
plt.title("Gráfico 1")
plt.xlabel('Eixo x')
plt.ylabel('Eixo y')
plt.legend()
plt.subplot(122) # Adiciona um grid de subplots a figura: 1 linha, 2 colunas - Figura 2            
plt.plot(x, x, 'r--', label='eq_1')
plt.plot(x**2, x, 'b--', label='eq_2')
plt.plot(x**3, x, 'g--', label='eq_3')
plt.title("Gráfico 2")
plt.xlabel('Novo eixo x')
plt.ylabel('Novo eixo y')
plt.legend()
--------------------------------------------------------------------------------------------------------
# Que tal treinar e explorar utilizando o simulador a seguir.
# Veja os exemplos que a própria ferramenta utiliza em sua página principal.
# Code adapted from Software Carpentry. Check out the full lesson here:
# http://swcarpentry.github.io/python-novice-inflammation/01-numpy.html

import numpy
import matplotlib.pyplot as plt

# Load data
data = numpy.loadtxt(fname='inflammation-01.csv', delimiter=',')
# Make Figure
fig = plt.figure(figsize=(5.0, 7.0))

# Create subplots in 3 rows and 1 column
axes1 = fig.add_subplot(3, 1, 1)
axes2 = fig.add_subplot(3, 1, 2)
axes3 = fig.add_subplot(3, 1, 3)

# Plot and label the average, max, and min of the data
axes1.set_ylabel('average')
axes1.plot(data.mean(axis=0))

axes2.set_ylabel('max')
axes2.plot(data.max(axis=0))

axes3.set_ylabel('min')
axes3.plot(data.min(axis=0))

fig.tight_layout()

plt.savefig("plot.png")
--------------------------------------------------------------------------------------------------------