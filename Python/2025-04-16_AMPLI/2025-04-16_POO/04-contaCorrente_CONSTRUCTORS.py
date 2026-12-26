# CONSTRUCTORS Conta Corrente
class ContaCorrente:
  def __init__(self):
    self._saldo = 0 # Mudei para 0; antes era "None"
  def depositar(self, valor):
    self._saldo += valor
  def consultar_saldo(self):
    return self._saldo
# Daqui em diante eu criei.
conta1 = ContaCorrente()
print(f"Saldo antes do depósito : {conta1.consultar_saldo()}\n")
print(f"Depositando 10.00 na conta1 {conta1.depositar(10)}\n")
print(f"Saldo atual {conta1._saldo}")
--------------------------------------------------------------------------------------------------------