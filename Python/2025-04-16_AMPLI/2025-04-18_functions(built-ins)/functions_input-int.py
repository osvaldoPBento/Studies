#mês,Resultado,Aumento
#1,200,-
#2,400,200
#3,600,200
#4,800,200
#5,1000,200
#6,1200,200
c = 200 # valor da constante
mes = input("Digite o mês que deseja saber o resultado: ") # Função para captura o mês que o cliente digitar
mes = int(mes) # Não esqueça de converter para numérico o valor captura pela função input()
r = c * mes # Equação do primeiro grau, também chamada função do primeiro grau ou de função linear.
print(f"A quantidade de peças para o mês {mes} será {r}") # Impressão do resultado usando string interpolada "f-strings" (PEP 498)

#Digite o mês que deseja saber o resultado: 30
#A quantidade de peças para o mês 30 será 6000
--------------------------------------------------------------------------------------------------------