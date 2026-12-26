# Biblioteca PANDAS 1 Métodos de leitura : json
import pandas as pd

head_json_file = pd.read_json("https://api.bcb.gov.br/dados/serie/bcdata.sgs.11/dados?formato=json").head()
print(type(head_json_file))
print()
print(head_json_file)
--------------------------------------------------------------------------------------------------------