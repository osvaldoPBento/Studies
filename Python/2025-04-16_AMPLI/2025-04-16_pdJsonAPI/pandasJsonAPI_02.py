# Biblioteca PANDAS 2 Métodos de leitura : csv
import pandas as pd


head_json_file = pd.read_csv("https://people.sc.fsu.edu/~jburkardt/data/csv/cities.csv").head()

print(type(head_json_file))
print()
print(head_json_file)
--------------------------------------------------------------------------------------------------------