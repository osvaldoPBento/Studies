print("Teste1") #teste1
numbers = set('0123456789')
num_odd = set('02468')
num_even = set('13579')

print(f"num_odd : {num_odd}")
print(f"num_even : {num_even}")
print(f"numbers : {numbers}")

print("União")
uniao = num_odd.union(num_even)
print(f"(num_odd + num_even = uniao) = {uniao}")
print("Diferença")
diferença_Positivos = numbers.difference(num_even)
print(f"(numbers - num_even = num_odd) = {diferença_Positivos}")
diferença_Impares = numbers.difference(num_odd)
print(f"(numbers - num_odd = num_even) = {diferença_Impares}")

print("Teste2") #teste2
print("Intersecção")
group_1 = set('abcdefghijkl')
group_2 = set('qwertyasdfgh')

intersecção = group_1.intersection(group_2)
print(intersecção)
--------------------------------------------------------------------------------------------------------