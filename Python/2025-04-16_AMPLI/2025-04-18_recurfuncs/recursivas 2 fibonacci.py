# Funções recursivas em Python 2
# url 'https://www.youtube.com/watch?v=fbj5Y19x0fs'
def fibonacci (num):
	if num <= 1:
		return num
	else:
		return fibonacci(num -1) + fibonacci (num -2)
x = int(input("Digite um número para cacular seu fibonacci"))
res = fibonacci(x-1)
print(f"O fibonacci de {x} é {res}")
--------------------------------------------------------------------------------------------------------