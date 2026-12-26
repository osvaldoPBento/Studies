## Exemplo de código escrito em módulos :

## arquivo : fib.py
def fib(n): # escreva a sequência de Fibonacci até n
  a, b = 0, 1
  while a < n:
    print(a, end=' ')
  print()  

## arquivo : fib2.py
def fib2(n): # retorno da sequência de Fibonacci até n
  result = []
  a, b = 0, 1
  while a < n:
    result.append(a)
    a, b, = b, a+b
  return result

## arquivo : hello.py
def hello():
  print('hello world')

# Módulos separados
import fib
import fib2
import hello
--------------------------------------------------------------------------------------------------------