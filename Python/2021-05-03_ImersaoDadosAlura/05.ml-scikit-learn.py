#biblioteca scikit-learn (scikit-learn.org/stable)
#comandos:
		
from sklearn.linear_model import LogisticRgression
from sklearn.linear_model_selection import train_test_split
x = dados_combinados.select_dtypes('float64')
y = dados_combinados['ativo_moa']
x_treino, x_teste, y_treino, y_teste = train_test_split(x, y, test_size = 0.2, random_state=376)
modelo_rlogistica = LogisticRegression(max iter=1000)
modelo_rlogistica.fit(x_treino, y_treino)
modelo_rlogistica.score(x_teste, y_teste)

from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score
modelo_dummy = DummyClassifier('most_frequent')
modelo_dummy.fit(x_treino, y_treino)
modelo_dummy.predict(x_teste)
accuracy_score(y_teste, previsao_dummy)

from sklearn.tree import DecisonTreeClassifier
x = dados_combinados.select_dtypes('float64')
y = dados_combinados['ativo_moa']
x_treino, x_teste, y_treino, y_teste = train_test_split(x, y, test_size = 0.2, random_state=376)
modelo_arvore = DeciciomTreeClassifier(max_depth =3)
modelo_arvore.fit(x_treino, Y_treino)
modelo_arvore.score(x_teste, y_teste)

from sklearn import tree
fig, ax = plt.subplots(figsize=(15, 10), facecolor='k')
tree.plot_tree(modelo_arvore,
		ax=ax,
		fontsize=10
		rounded=True,
		filled=True,
		feature_names=x_treino.columns,
		class_names=['Não Ativado', 'Ativado'])
plt.show()

from sklearn.tree import DecisonTreeClassifier
x = dados_combinados.select_dtypes('float64')
y = dados_combinados['ativo_moa']
x_treino, x_teste, y_treino, y_teste = train_test_split(x, y, test_size = 0.2, random_state=376)
teste=[]
treino[]
for i in range(1,15):
	modelo_arvore = DeciciomTreeClassifier(max_depth =3)
	modelo_arvore.fit(x_treino, Y_treino)
	teste.append(modelo_arvore.score(x_teste, y_teste))
	treino.append(modelo_arvore.score(x_treino, y_treino))

dados_combinados.drop(['id', 'n_moa', 'ativo_moa', 'composto'], axis=1)
pd.get_dummies(dados_combinados, columns=['tratamento', 'dose', 'tempo'])

from sklearn.ensemble import RandomForestClassifier
x = dados_combinados.drop(['id', 'n_moa', 'ativo_moa'])
x = pd.get_dummies(x, columns=['tratamento', 'dose', 'tempo'])
y = dados_combinados['ativo_moa']
x_treino, x_teste, y_treino, y_teste = train_test_split(x, y, test_size = 0.2, random_state=376)
modelo_randomforest = RandomForestClassifier()
modelo_randomforest.fit(x_treino, Y_treino)
modelo_randomforest.score(x_teste, y_teste)
