# RASPAGEM DE DADOS Simples Com Bibilioteca REQUESTS e BEAUTIFUL SOUP 2
import requests
from bs4 import BeautifulSoup

texto_string = requests.get('https://www.nytimes.com/interactive/2017/06/23/opinion/trumps-lies.html').text
bsp_texto = BeautifulSoup(texto_string, 'html.parser')
lista_noticias = bsp_texto.find_all('span', attrs={'class':'short-desc'})

dados = []

for noticia in lista_noticias:
  data = noticia.contents[0].text.strip() + ', 2017' # Dessa informação <strong>Jan. 25 </strong> vai extrair Jan. 25, 2017
  comentario = noticia.contents[1].strip().replace("“", '').replace("”", '')
  explicacao = noticia.contents[2].text.strip().replace("(", '').replace(")", '')
  url = noticia.find('a')['href']
  dados.append((data, comentario, explicacao, url))

print(dados[1])
#print(dados)
--------------------------------------------------------------------------------------------------------