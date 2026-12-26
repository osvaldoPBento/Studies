def imprimir_mensagem(disciplina, curso):
  print(f"Minha primeira função em Python desenvolvida na disciplina: {disciplina}, do curso: {curso}.")
  
imprimir_mensagem("Python", "ADS")
--------------------------------------------------------------------------------------------------------
def imprimir_mensagem(disciplina, curso):
  print(f"Minha primeira função em Python desenvolvida na disciplina: {disciplina}, do curso: {curso}.")
  
resultado = imprimir_mensagem("Python", "ADS")
print(f"Resultado = {resultado}")
--------------------------------------------------------------------------------------------------------
def imprimir_mensagem(disciplina, curso):
  return f"Minha primeira função em Python desenvolvida na disciplina: {disciplina}, do curso: {curso}."
  
mensagem = imprimir_mensagem("Python", "ADS")
print(mensagem)
--------------------------------------------------------------------------------------------------------