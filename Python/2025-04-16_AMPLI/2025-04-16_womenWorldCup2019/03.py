# Meus testes com datetime to figure out the string-time-format for:
# REVERSE ENGINEERING the json for:
#
# BIBLIOTECA requests na Copa Feminina 2019
# ----------------------- VS -----------------------
# BIBLIOTECA requests na Copa Feminina 2019 MY GUEST
#
import datetime as dt

# Observando os métodos da biblioteca
hoje = dt.datetime.today().utcnow().isoformat() + 'ZGMT'
print('hoje :', hoje, '\n')
hoje1 = str(hoje)
print(hoje1)

#--------------------------- string no Json ---------------------------
#data_como_texto1 = "1999-06-11 12:02:31.000000" # my wrong guest
data_como_texto1 = "1999-06-11T12:02:31Z" # Right string format for the "json"

#--------------------------- ETL com syntaxe da aula ---------------------------
# string, string to data, to format
data = data_como_texto1 # extrai a data
#data1 = dt.datetime.strptime(data, "%Y-%m-%d %H:%M:%S.%f") # %f milisegundos (6 digitos)
#data1 = dt.datetime.strptime(data, "%Y-%m-%d %H:%M:%S") # my wrong guest (sem a letra 'Z')
data1 = dt.datetime.strptime(data, "%Y-%m-%dT%H:%M:%SZ") # Right string format for the "json"
data2 = data1.strftime("%d/%m/%Y") # formata

#Acomphanando as transfomações
print(data)
print(data1)
print(data2)
--------------------------------------------------------------------------------------------------------