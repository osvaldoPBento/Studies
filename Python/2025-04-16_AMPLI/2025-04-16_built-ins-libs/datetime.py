# DATE & TIMES WAYS
import datetime as dt

# Operações com data e hora
print('Operações com data e hora :\n')
hoje = dt.datetime.today()
print('hoje :', hoje, '\n')
ontem = hoje - dt.timedelta(days=1)
print('ontem :', ontem, '\n')
uma_semana_atras = hoje - dt.timedelta(weeks=1)
print('uma_semana_atras :', uma_semana_atras, '\n')
agora = dt.datetime.now()
print('agora :', agora, '\n')
duas_horas_atras = agora - dt.timedelta(hours=2)
print('duas_horas_atras :', duas_horas_atras, '\n')

# Formatação
hoje_formatado = dt.datetime.strftime(hoje, "%d-%m-%Y")
print('hoje_formatado :', hoje_formatado, '\n')

#https://docs.python.org/3/library/datetime.html#strftime-strptime-behavior
ontem_formatado = dt.datetime.strftime(ontem, "%d de %B de %Y")
print('ontem_formatado :', ontem_formatado, '\n')

# Converção de string para data
data_string = '11/06/2019 15:30'
print('data_string :', data_string, '\n')
data_dt = dt.datetime.strptime(data_string, "%d/%m/%Y %H:%M")
print('data_dt :', data_dt, '\n')
--------------------------------------------------------------------------------------------------------