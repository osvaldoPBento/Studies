salario = 0
salario = float(input("Digite o salário do colaborardor:"))

if salario <= 1903.98:
  print(f"O colaborador isento de imposto.")
elif salario <= 2826.65:
  print(f"O colaborador deve pagar R$ 142,80 de imposto.")
elif salario <= 3751.05:
  print(f"O colaborador deve pagar R$ 345,80 de imposto.")
elif salario <= 4664.68:
  print(f"O colaborador deve pagar R$ 636,13 de imposto.")
else:
  print(f"O colaborador de ve pagar R$ 869,36 de imposto.")
--------------------------------------------------------------------------------------------------------
# "http://receita.economia.gov.br/acesso-rapido/tributos/irpf-imposto-de-renda-pessoa-fisica#calculo_mensal_IRPF"

salario = 0
salario = float(input("Digite o salário do colaborardor:"))

if salario <= 1903.98:
  print(f"O colaborador isento de imposto.")
  print(f"Salário a receber = {salario}")
elif salario <= 2826.65:
  print(f"O colaborador deve pagar R$ 142,80 de imposto.")
  print(f"Salário a receber = {salario -142.80}")
elif salario <= 3751.05:
  print(f"O colaborador deve pagar R$ 345,80 de imposto.")
  print(f"Salário a receber = {salario -345.80}")
elif salario <= 4664.68:
  print(f"O colaborador deve pagar R$ 636,13 de imposto.")
  print(f"Salário a receber = {salario -636.13}")
else:
  print(f"O colaborador deve pagar R$ 869,36 de imposto.")
  print(f"Salário a receber = {salario - 869.36}")
--------------------------------------------------------------------------------------------------------