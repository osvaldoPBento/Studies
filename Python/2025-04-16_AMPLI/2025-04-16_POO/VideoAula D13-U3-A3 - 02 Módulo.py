# VideoAula D13-U3-A3 - 02 Módulo

# inicio do arquivo 'main.py' ou 'modulo'
import Classe

conta1 = Classe.Conta('Marcio', 2)
conta1.Depositar(200.0)
print(conta1.getCliente())

conta2 = Classe.Conta('Ana', 3)
conta2.Depositar(200.0)

conta1.Transferencia(conta2, 100)

print(conta1.Saldo())

# inicio do arquivo 'Classe.py'
class Conta:
  def __init__ (self, nome, numero):
    self.cliente = nome
    self.num = numero
    self.saldo = 0.0

  def Saldo(self):
    return self.saldo

  def getCliente(self):
    return self.cliente

  def Depositar(self, valor):
    self.saldo += valor

  def Transferencia(self, conta, valor):
    self.saldo = self.saldo - valor
    conta.saldo = conta.saldo + valor
--------------------------------------------------------------------------------------------------------