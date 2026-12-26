# BIBLIOTECA requests na Copa Feminina 2019 MY GUEST
# primeiro passo extrair as informações com o request utilizando o método json().
import json
import datetime as dt
# import requests # Tive q modificar um pouco para seguir com o estudo...
# -------------------------- (Site:OFFLINE) --------------------------
#jogos = requests.get('http://worldcup.sfg.io/matches').json() # ***** @ 2023/06/09 : Offline for maintenance
with open('jogos.json') as j:
  jogos = json.load(j)
print(type(jogos))

# segundo passo: percorrer cada dicionário da lista (ou seja, cada jogo) extraindo as informações
info_relatorio = []
file = open('relatorio_jogos.txt', "w") # cria um arquivo txt na pasta em que está trabalhando.

for jogo in jogos:
#------- (código diferente por que tive que inventar um json) -------
  scan_round_names = str(jogos)
  count_rounds = scan_round_names.count("{'name':")
  for r in range(count_rounds):
    scan_matches_in_round = str(jogo["rounds"][r].items())
    count_matches = scan_matches_in_round.count("{'num':")
    for m in range(count_matches):
      data = jogo["rounds"][r]["matches"][m]["datetime"] # extrai a data
      data = dt.datetime.strptime(data, "%Y-%m-%dT%H:%M:%SZ") # converte de string para data
      data = data.strftime("%d/%m/%Y") # formata
      nome_time1 = jogo["rounds"][r]["matches"][m]["home_team_country"]
      nome_time2 = jogo["rounds"][r]["matches"][m]["away_team_country"]
      gols_time1 = jogo["rounds"][r]["matches"][m]["home_team_goals"]
      gols_time2 = jogo["rounds"][r]["matches"][m]["away_team_goals"]
      linha = f"({data}) - {nome_time1} x {nome_time2} = {gols_time1} a {gols_time2}"
#------- (código diferente por que tive que inventar um json) -------
      file.write(linha + '\n') # escreve a linha no arquivo txt
      info_relatorio.append(linha)
file.close() # é preciso fechar o arquivo

print(info_relatorio[:5]) # Exibir 5 primeiras linhas do relatorio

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
#
# TRIED lines code:
#
# from pathlib import Path
# jogos = Path('jogos.txt').read_text()
--------------------------------------------------------------------------------------------------------