import json
import os

DATA_FILE = "data/matches.json"

def carregar_partidas():
    if not os.path.exists(DATA_FILE):
        return []
    
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)
    
def salvar_partidas(partidas):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(partidas, file, indent=4)

def validar_data(data):
    partes = data.split("-")

    if len(partes) != 3:
        return False
    
    ano, mes, dia = partes

    if len(ano) !=4 or len(mes) !=2 or len(dia)!=2:
        return False
    
    if not (ano.isdigit() and mes.isdigit() and dia.isdigit()):
        return False
    
    return True

def adicionar_partida():
    partidas = carregar_partidas()

    print("\n🎮 Nova partida")

    while True:
        date = input("Data (YYYY-MM-DD): ")

        if validar_data(date):
            break
        else:
            print("⚠️  Data inválida! Use o formato YYYY-MM-DD (ex: 2026-02-12)")

    agent = input("Agente jogado (Omem/Brim/Sova): ")
    map_name = input("Mapa: ")
    result = input("Resultado (Win/Loser): ")

    kills = int(input("Kills: "))
    deaths = int(input("Mortes: "))
    assists = int(input("Assistencias: "))

    partida = {
        "date": date,
        "agent": agent,
        "map": map_name,
        "result": result,
        "kills": kills,
        "deaths": deaths,
        "assists": assists
    }

    partidas.append(partida)
    salvar_partidas(partidas)

    print("\n✅ Partida salva com sucesso !")