# Criando MÉTODO, instanciando CLASSE e invocando MÉTODO Calculadora
class Calculadora:
  def somar(self, n1, n2):
    return n1 + n2
  def subtrair(self, n1, n2):
    return n1 - n2
  def multiplicar(self, n1, n2):
    return n1 * n2
  def dividir(self, n1, n2):
    return n1 / n2
  def dividir_resto(self, n1, n2):
    return n1 % n2

calc = Calculadora()
print('Soma:', calc.somar(4, 3))
print('Subtração:', calc.subtrair(13, 7))
print('Multiplicação:', calc.multiplicar(2, 4))
print('Divisão:', calc.dividir(16, 5))
print('Resto da divisão:', calc.dividir_resto(7, 3))
--------------------------------------------------------------------------------------------------------