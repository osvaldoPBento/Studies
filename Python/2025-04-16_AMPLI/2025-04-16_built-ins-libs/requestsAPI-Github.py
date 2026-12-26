# BIBLIOTECA requests
import requests

info = requests.get('https://api.github.com/events') # *** requests.get (Amount of DATA : Variable at each call/request)
info.headers

print(info.headers['date']) # Data de extração
print(info.headers['server']) # Servidor de origem
# Commented 'cause DIDN'T WORK
# print(info.headers['status']) # Status HTTP da extração, 200 é ok
# Commented 'cause DIDN'T WORK
print(info.encoding) # Encoding do texto
print(info.headers['last-modified']) # Data da última modificação da informação

texto_str = info.text # ***
print(type(texto_str))
texto_str_100 = texto_str[:100] # exibe somente os 100 primeiros caracteres[:100]
#print(texto_str_100) # exibe somente os 100 primeiros caracteres
print('\n', texto_str) # Commented 'cause TOO MUCH DATA 146,580 caracters

texto_json = info.json() # ***
print(type(texto_json)) # output: <class 'list'>
print(texto_json[0])
--------------------------------------------------------------------------------------------------------