mapa = {'droga': 'composto'} 
#(objeto "mapa" dados do dicionario "'droga': 'composto'}")
dados.rename(columns=mapa)
#(Complicando com duas linhas por que?) renomeando a  coluna "droga" para "composto"
dados.rename(columns=mapa, inplace=True)
#"inplace=True" para gravar a renomeação do comando mais acima permanentemente no projeto/dataset
#biblioteca seaborn
import seaborn as sns
#(sns sendo alias "padrão"(boas praticas) para chamar a biblioteca "importada")
import matplotlib.pyplot as plt
#(plt sendo alias "padrão"(boas praticas) para chamar a biblioteca "importada")
sns.set()
#carrega as configurações padrão dos graficos da biblioteca Seaborn
plt.figure(figsize=(10, 8))
#define o tamanho do espaço/imagem reservada ao grafico que será exibido com o comando "sns.countplot(x..." o qual será chamado mais abaixo
cod_compostos = dados['composto'].value_counts().index[0:5]
#objeto: "cod_compostos" recebe uma lista com os valores das 5 primeiras linhas da coluna : "['composto']"
dados.query('composto in  @cod_compostos')
#(Filtro) Carrega na tela apenas as linhas tabela "dados" que a coluna "composto" contenha un dos valores da lista "cod_compostos" 
sns.countplot(x = 'composto', data=dados.query('composto in  @cod_compostos'))
#Retorna em grafico de barra apenas as linhas filtradas pelo comando "...dados.query('composto in  @cod_compostos'))";
#sendo a coluna "composto" o eixo "X" do grafico e "...data=..." o que desejamos exibir no grafico
ax = sns.countplot(x = 'composto', data=dados.query('composto in  @cod_compostos'))
#o objeto "ax" recebe o grafico que foi criado com os comandos acima
ax.set_title('Top 5 compostos')
#o trecho ".set_title('Top 5 compostos')" exibe um titulo no grafico/objeto "ax"
plt.show()
#Quando este comando é escrito/executado o grafico será exibido sem a linha tipo "debug"
len(dados['g-0'].unique())
#retorna a contagem de valores unicos na coluna "g-0"
dados['g-0'].min()
#retorna o menor valor encontrado na coluna "g-0"
dados['g-0'].max()
#retorna o maior valor encontrado na coluna "g-0"
dados['g-0'].mean()
#retorna o valor médio encontrado na coluna "g-0"
dados.describe()
#retorna tabela "dados" exibindo uma coluna "count" a qual informa algumas contagens(medias, minimo, maximo, devio padrao e porcentagem dos quartils)
dados['g-0'].hist()
#Exibe um grafico histograma
dados['g-0'].hist(bins = 100)
#o parametro "bins" controla em quantas "caixas" os valores serão distribuidos
dados.loc[:, 'g-0': 'g-771'].describe()
#retorna tabela "dados" exibindo uma coluna "count" a qual informa algumas contagens(medias, minimo, maximo, devio padrao e porcentagem dos quartils)
".loc" recebe como parametros o range de linhas e colunas
#no código acima não foi informado em quais linhas termina e começa a exibição (:)
#no código acima foi informado em quais colunas termina e começa a exibição (g-0:g-771)
dados.loc[:, 'g-0': 'g-771'].describe().T
#".T" Tranforma (transpose) colunas em linhas
dados.loc[:, 'g-0': 'g-771'].describe().T['mean'].hist(bins = 50)
#combinação dos metodos da descritos acima
sna.boxplot(x='g-0' , data=dados)
#Exibe grafico boxplot da coluna "g-0"	
sna.boxplot(x='g-0' , y='tratamento', data=dados)
#Exibe grafico os boxplot das colunas: "g-0" e "tratamento"