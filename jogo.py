import random
import os

print("Bem vindo ao jogo de Pedra, Papel e Tesoura.")

comecar_jogo = True
continuar_jogo = True
escolhas_possiveis = ["pedra", "papel", "tesoura"]
vitorias = {
    "pedra": "tesoura",
    "tesoura": "papel",
    "papel": "pedra"
}

placar_jogador = 0
placar_maquina = 0
placar_empates = 0

while comecar_jogo:

    escolha_jogador = input("Qual você escolhe ? Pedra, Papel ou Tesoura ? ").lower()
    escolha_maquina = random.choice(escolhas_possiveis)

    if escolha_jogador not in escolhas_possiveis:
        print("Escolha inválida.")
        continue

    print(f"Jogador escolheu: {escolha_jogador}")
    print(f"A máquina escolheu: {escolha_maquina}")

    if escolha_jogador == escolha_maquina:
        print("Empate.")
        placar_empates += 1
    elif vitorias[escolha_jogador] == escolha_maquina:
        print("Parabéns, você ganhou!!")
        placar_jogador += 1
    else:
        print("A máquina ganhou.")
        placar_maquina +=1

    print("\nPLACAR:")
    print(f"Jogador: {placar_jogador}")
    print(f"Máquina: {placar_maquina}")
    print(f"Empates: {placar_empates}\n")

    while continuar_jogo:
        continuar = input("Deseja continuar jogando ? (s/n) ").lower()
        if continuar == "s":
            os.system("cls")
            break
        elif continuar == "n":
            print("Obrigado por jogar!")
            comecar_jogo = False
            break
        else:
            print("Comando inválido.")
            continue