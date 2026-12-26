# Método construtor na herança e sobrescrita (polimorfismo)
class int42(int): # Inventando a class int42
  def __init__(self, n):
    int.__init__(n)
  def __add__(a,b): # Inventando que (7+13 = 713) na verdade é 42 
    return 42
  def __str__(n):
    return 'str42'

a = int42(7)
b = int42(13)
print(a+b)
print(a)
print(b)
# Para comparação segue o comportamento da classe(built-in) int
c = int(7)
d = int(13)
print(c+d)
print(c)
print(d)
--------------------------------------------------------------------------------------------------------