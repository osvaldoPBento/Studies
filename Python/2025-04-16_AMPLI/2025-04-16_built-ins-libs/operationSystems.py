# OPERATIONAL SYSTEM WAYS
import os
#os.getcwd(): retorna string caminho do diretório de trabalho
print('os.getcwd():')
print(os.getcwd())

#os.listdir(path='.'): retorna uma lista com todas as entradas de um diretório.
#Se não for especificado um caminho, então a busca é realizada em outro diretório de trabalho
print("\n os.listdir(path='.') :")
print(os.listdir(path='.'))

#os.cpu_count(): retorna um inteiro com o número de CPUs do sistema.
print('\n os.cpu_count() :')
print(os.cpu_count())

#os.getlogin(): retorna o nome do usário logado.
print('\n os.getlogin() :')
print(os.getlogin()) # Testar em LocalMachine

#os.getenv(key): retorna uma string com o conteúdo de uma variável de ambiente especificada na key. 
print('\n os.getenv(key) :')
print(os.getenv(ComputerName)) # Testar em LocalMachine

#os.getpid(): retorna o id do processo atual.
print('\n os.getpid() :')
print(os.getpid())
--------------------------------------------------------------------------------------------------------