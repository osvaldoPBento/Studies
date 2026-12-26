# VideoAula D13-U2-A3 Dicionario
aluno = dict()

aluno['nome'] = str(input('Nome:'))
aluno['media'] = float(input('Media:'))

if aluno['media'] >= 7:
  aluno['situacao'] = "aprovado"
else:
  aluno['situacao'] = "Reprovado"
for x, y in aluno.items():
  print(f'-{x} é igual a {y}')

print(aluno.keys())
print(aluno.values())
--------------------------------------------------------------------------------------------------------