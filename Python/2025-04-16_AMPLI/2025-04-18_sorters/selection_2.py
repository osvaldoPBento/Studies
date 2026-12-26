# selection sort versão 2
# Código mal implementado !!! Fiz pequenos reparos
def executar_selection_sort_2(lista):
  lista_ordenada = []
  while lista:
    minimo = min(lista)
    lista_ordenada.append(minimo)
    lista.remove(minimo)
    
  #return lista_ordenada
  print(lista_ordenada) # Minha modificação

lista = [10, 9, 5, 8, 11, -1, 3]
executar_selection_sort_2(lista)
print(lista) # O retorno é "NONE" e não a lista ordenada***
--------------------------------------------------------------------------------------------------------