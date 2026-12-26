def converter_mes_para_extenso(data):
  mes = '''janeiro fevereiro março
  abril maio junho julho agosto
  setembro outubro novembro
  dezembro'''.split()
# The split() method splits a string into a list.
# You can specify the separator, default separator is any whitespace
# "https://www.w3schools.com/python/ref_string_split.asp"
  d, m, a = data.split('/')
  mes_extenso = mes[int(m) - 1] # O mês 1, estará na posição 0!
  
  return f'{d} de {mes_extenso} de {a}'

print(converter_mes_para_extenso('10/05/2021'))
--------------------------------------------------------------------------------------------------------