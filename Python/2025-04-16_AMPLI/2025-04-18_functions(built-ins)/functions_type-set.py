vogais_1 = {'aeiou'} # sem uso do contrutor
print(type(vogais_1), vogais_1)

vogais_2 = set('aeiouaaaaaa') # constructor com string ***
print(type(vogais_2), vogais_2)

vogais_3 = set(['a', 'e', 'i', 'o', 'u']) # conctrutor com lista
print(type(vogais_3), vogais_3)

vogais_4 = set(('a', 'e', 'i', 'o', 'u')) # conctrutor com tupla
print(type(vogais_4), vogais_4)

novo_conjunto = set("banana") # *** SET elimina itens repetidos
--------------------------------------------------------------------------------------------------------