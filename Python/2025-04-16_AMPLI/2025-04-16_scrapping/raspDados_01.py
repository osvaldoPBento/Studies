# RASPAGEM DE DADOS Simples Com Bibilioteca REQUESTS e BEAUTIFUL SOUP 1
import requests
from bs4 import BeautifulSoup

texto_string = requests.get('https://www.nytimes.com/interactive/2017/06/23/opinion/trumps-lies.html').text

bsp_texto = BeautifulSoup(texto_string, 'html.parser')
lista_noticias = bsp_texto.find_all('span', attrs={'class':'short-desc'})
print(type(bsp_texto))
print(type(lista_noticias))
print(lista_noticias[5])
--------------------------------------------------------------------------------------------------------