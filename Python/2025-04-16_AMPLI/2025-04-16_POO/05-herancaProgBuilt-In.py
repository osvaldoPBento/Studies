# Classes e HERENÇAS Programadas e Built-in  
class Pessoa:
  def __init__(self):
    self.cpf = None
    self.nome = None
    self.endereco = None

class Funcionario(Pessoa):
  def __init__(self):
    self.matricula = None
    self.salario = None
  def bater_ponto(self):
    #codigo aqui
    pass

class Cliente(Pessoa):
  def __init__(self):
    self.codigo = None
  def fazer_compra(self):
    #codigo aqui
    pass
  def pagar_conta(self):
    #codigo aqui
    pass

f1 = Funcionario()
f1.nome = "Funcionario A"
print(f1.nome)
c1 = Cliente()
c1.cpf = "111.111.111-11"
print(c1.cpf)

# Exibindo os métodos mágicos
# (herdados da classe_base object (Python built-in))
# print(dir(Pessoa()))      # linha original ***
list = (dir(Pessoa()))      # my MOD ***
for x in range(len(list)):  # my MOD ***
    print(list[x])          # my MOD *** cada método uma linha
--------------------------------------------------------------------------------------------------------