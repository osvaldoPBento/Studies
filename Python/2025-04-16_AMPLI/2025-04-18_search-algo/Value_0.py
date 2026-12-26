def procurar_valor(lista, valor):
  tamanho_lista = len(lista)
  for i in range(tamanho_lista):
    if valor == lista[i]:
      return i
  return None

vogais = 'aeiou'
resultado = procurar_valor(lista=vogais, valor='o')
if resultado != None:
  print(f"Valor encontrado na posição {resultado}")
else:
  print("Valor não encontrado")
--------------------------------------------------------------------------------------------------------