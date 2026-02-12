from tracker import adicionar_partida, carregar_partidas

def listar_partidas():
    partidas = carregar_partidas()

    if not partidas:
        print("\n⚠️  Nenhuma partida registrada ainda. ")
        return
    
    print("\n📜 Histórico de Partidas:\n")

    numero = 1 # controlador manuel

    for partida in partidas:
        print(f"🎮 Partida {numero}")
        print(f"Data: {partida['date']}")
        print(f"Agente: {partida['agent']}")
        print(f"Mapa: {partida['map']}")
        print(f"Resultado: {partida['result']}")
        print(f"KDA: {partida['kills']}/{partida['deaths']}/{partida['assists']}")
        print("-" * 30)

        numero += 1 # aumento o controlador
        
def menu():
    while True:
        print("\n=== Valorant Match Tracker ===")
        print("1. Adicionar partida")
        print("2. Listar partidas")
        print("3. Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
                adicionar_partida()
        elif opcao == "2":
                listar_partidas()
        elif opcao == "3":
            print("Saindo... GG")
            break
        else:
            print("Opção inválida !!")


if __name__ == "__main__":
     menu()  