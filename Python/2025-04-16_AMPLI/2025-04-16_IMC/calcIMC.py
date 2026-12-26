# Calculadora IMC - Trabalho Disciplina 13 Linguagem de Programação
def faixa_tabela(imc): # fonte : 'https://pt.wikipedia.org/wiki/%C3%8Dndice_de_massa_corporal'
# https://hackr.io/blog/python-conditional-statements-switch-if-else
  if imc >= 40.:
    msg = "Obesidade III"
  elif 35. <= imc < 39.99 :
    msg = "Obesidade II"
  elif 30. <= imc < 34.99 :
    msg = "Obesidade I"
  elif 25. <= imc < 29.99 :
    msg = "Acima do peso"
  elif 18.50 <= imc < 24.99 :
    msg = "Peso normal"
  elif 17. <= imc < 18.49 :
    msg = "Abaixo do peso"
  else: # imc > 17
    msg = "Muito abaixo do peso"

  return msg

def calc_imc(peso, altura):
  altura = treat_string(altura)
  peso = treat_string(peso)
  indice = peso / (altura*2)
  indice = round(indice,2)
  return indice

def treat_string(string):
  for c in string:
    if c == ',':
      string = string.replace(',', '.')
      string = float(string)
    continue
  else:
    string = float(string)

  return string

altura = input("Digite sua altura e digite enter :")
peso = input("Digite sue peso e digite enter :")

resultado = calc_imc(peso, altura)
mensagem = faixa_tabela(resultado)
print(f"\nSeu IMC é {resultado}\n{mensagem}")

"""
"Muito abaixo do peso" ( > 17)
"Abaixo do peso" (=> 17. & <= 18.49)
"Peso normal" (=> 18.50 & <= 24.99)
"Acima do peso" (=> 25. & <= 29.99)
"Obesidade I" (=> 30. & <= 34.99)
"Obesidade II" (=> 35. & <= 39.99)
"Obesidade III" (=> 40.)"""
--------------------------------------------------------------------------------------------------------