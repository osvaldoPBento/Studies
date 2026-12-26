# RASPAGEM DE DADOS Simples Com Bibilioteca REQUESTS
import requests

texto_string = requests.get('https://www.nytimes.com/interactive/2017/06/23/opinion/trumps-lies.html').text
print(texto_string[:100])
--------------------------------------------------------------------------------------------------------