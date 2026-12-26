# **kwargs allows you to pass KEYWORDED variable length of arguments to a function.
# You should use **kwargs if you want to handle named arguments in a function.
# 'https://book.pythontips.com/en/latest/args_and_kwargs.html'
def imprimir_parametros(**kwargs):
  print(f"Tipo de objeto recebido ={type(kwargs)}\n")
  qtde_parametros = len(kwargs)
  print(f"Quantidade de parâmetros = {qtde_parametros}")
  
  for chave, valor in kwargs.items():
    print(f"variável ={chave}, valor ={valor}")

print("\nChamada 1")
imprimir_parametros(cidade="São Paulo", idade=33, nome="João")

print("\nChamada 2")
imprimir_parametros(desconto=10, valor=100)
--------------------------------------------------------------------------------------------------------