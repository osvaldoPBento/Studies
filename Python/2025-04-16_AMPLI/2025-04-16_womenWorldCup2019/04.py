# DATA VISUALIZATION (WWC MATCHES PER DAY)
# In [18_pt_1]:
import matplotlib.pyplot as plt

# In [14]: # ler o arquivo salvo
file = open('relatorio_jogos.txt', 'r')
# print('file = ', file, '\n')
info_relatorio = file.readlines()
file.close()
#print("linha 1 = ", info_relatorio[0])

# In [15]: # Extrair somente a parte 'dd/mm' da linha
datas = [linha[1:6] for linha in info_relatorio]
# print(sorted(datas))
# In [16]:
datas_count = [(data, datas.count(data)) for data in set(datas)]
# print(datas_count)
# In [17]:
datas_count = dict(datas_count)
# print(datas_count)

# In [18_pt_2]::
# %matplotlib inline # Not Necessary using Trinket.io IDE

eixo_x = datas_count.keys()
eixo_y = datas_count.values()
plt.figure(figsize=(15, 5))
plt.xlabel('Dia do mês')
plt.ylabel('Quantidade de jogos')
plt.xticks(rotation=45)
plt.bar(eixo_x, eixo_y)
plt.show()
--------------------------------------------------------------------------------------------------------