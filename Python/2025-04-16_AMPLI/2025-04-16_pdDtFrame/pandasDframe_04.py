# Bibilioteca PANDAS 4 - Construtor DataFrame com dicionário
import pandas as pd

dados = {
  'nomes': 'Howard Ian Peter Jonah Kellie'.split(),
  'cpfs' : '111.111.111-11 222.222.222-22 333.333.333-33 444.444.444-44 555.555.555-55'.split(),
  'emails' : 'risus.varius@dictumPhasellusin.ca Nunc@vulputate.ca fames.ac.turpis@cursusa.org non@felisullamcorper.org eget.dictum.placerat@necluctus.co.uk'.split(),
  'idades' : [32, 22, 25, 29, 38]
}
print(type(dados))
print(dados)
print()
print(type(pd.DataFrame(dados)))
print(pd.DataFrame(dados))
--------------------------------------------------------------------------------------------------------