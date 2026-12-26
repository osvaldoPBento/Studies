# BIBLIOTECA requests na Copa Feminina 2019
# primeiro passo extrair as informações com o request utilizando o método json().
import requests
import datetime as dt

jogos = requests.get('http://worldcup.sfg.io/matches').json() # ***** @ 2023/06/09 : Offline for maintenance
print(type(jogos))

# segundo passo: percorrer cada dicionário da lista (ou seja, cada jogo) extraindo as informações
info_relatorio = []
file = open('relatorio_jogos.txt', "w") # cria um arquivo txt na pasta em que está trabalhando.
for jogo in jogos:
    data = jogo['datetime'] # extrai a data
    data = dt.datetime.strptime(data, "%Y-%m-%dT%H:%M:%SZ") # converte de string para data
    data = data.strftime("%d/%m/%Y") # formata
    nome_time1 = jogo['home_team_country']
    nome_time2 = jogo['away_team_country']
    gols_time1 = jogo['home_team']['goals']
    gols_time2 = jogo['away_team']['goals']
    linha = f"({data}) - {nome_time1} x {nome_time2} = {gols_time1} a {gols_time2}"
    file.write(linha + '\n') # escreve a linha no arquivo txt
    info_relatorio.append(linha)
file.close() # é preciso fechar o arquivo

print(info_relatorio[:5])

# Site usado na aula:
# ***** 'http://worldcup.sfg.io/matches' @ 2023/06/09 : Offline for maintenance
#
# Provavelmente copiou o código da aula from :
# 'https://gist.github.com/fmasanori/1288160dad16cc473a53'
# 'https://github.com/estiens/world_cup_json'
#
# FONTES Testadas:
#
# Site(s):
#
# 'https://www.fifa.com/tournaments/womens/womensworldcup/france2019/match-center'
# 'https://www.cbf.com.br/pelo-mundo/internacional/copa-do-mundo-feminina/copa-do-mundo-futebol-feminino-2019?phase=groups'
# 'https://worldcupjson.net/'
# 'https://worldcup.cole.ws/'
#
# File(s):
# 'match-schedule-fifa-womens-world-cup-france-2019.pdf'
--------------------------------------------------------------------------------------------------------