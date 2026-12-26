# Criando MÉTODO, instanciando CLASSE e invocando MÉTODO Mensagem
class PrimeiraClasse:
  def imprimir_mensagem(self, nome):# Criando um método
    print(f"Olá {nome}, seja bem vindo!")

objeto1 = PrimeiraClasse() # Instanciando um objeto do tipo PrimeiraClasse

objeto1.imprimir_mensagem('João') # Invocando o método
--------------------------------------------------------------------------------------------------------