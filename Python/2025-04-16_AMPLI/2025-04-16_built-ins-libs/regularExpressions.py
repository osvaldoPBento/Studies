# REGULAR EXPRESSIONS WAYS
import re

string = 'meuArquivo_20-01-2020.py'
padrao = "[a-zA-Z]*"
print('Regular Expression em :\n', string)
print('\n Results :')

#re.search(pattern, string, flags=0): varre a string procurando o primeiro local
#onde o padrão de expressão regular produz uma correspondência e o retorna.
#Retorna None se nenhuma correspondência é achada.
print("\n re.search(pattern, string, flags=0) :")
texto1 = re.search(padrao, string).group()
print(texto1)

#re.match(pattern, string, flags=0): procura por um padrão no começo da string.
#Retorna None se a sequência não corresponder ao padrão.
print("\n re.match(pattern, string, flags=0) :")
texto2 = re.match(padrao, string).group()
print(texto2)

#re.split(pattern, string, maxsplit=0, flags=0): divide uma string pelas ocorrências do padrão.
print("\n re.split(pattern, string, maxsplit=0, flags=0) :")
texto3 = re.split("_", string)[0]
print(texto3)
--------------------------------------------------------------------------------------------------------