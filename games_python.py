# Games Python

import os
import random

# Pedra Papel e Tesoura
def ppt():
    print("\n\tBem vindo ao jogo do Pedra, Papel e Tesoura\n")

    opcoes = ["pedra", "papel", "tesoura"]

    while True:

        jogador = input("Digite a opção que deseja jogar (pedra/papel/tesoura): ")

        if jogador not in opcoes:
            print("Entrada inválida. Digite apenas: pedra, papel ou tesoura.\n")
            continue

        maquina = random.choice(opcoes)

        print(f"Sua escolha foi: {jogador}")
        print(f"Escolha da máquina: {maquina}")

        if jogador == maquina:
            print("EMPATE!")

        elif (jogador == "pedra" and maquina == "tesoura") or \
             (jogador == "papel" and maquina == "pedra") or \
             (jogador == "tesoura" and maquina == "papel"):
            print("VITÓRIA!")

        else:
            print("DERROTA!")

        resposta = input("Deseja jogar novamente? [S/N]: ")

        if resposta == "S" or resposta == "s" or resposta == "Sim" or resposta == "sim":
            continue
        elif resposta == "N" or resposta == "n" or resposta == "Nao" or resposta == "nao" or resposta == "Não" or resposta == "não":
            print("Obrigado por jogar!")
            break
        else:
            print("Resposta inválida. Encerrando o jogo.")
            break


def menu():

    print(" \n\tSeja bem vindo ao Python Games ")
    print(" ")
    print("\n1- Jogo do Pedra, Papel e Tesoura")

    jogo = int(input("\nDigite o numero de jogo: "))

    if jogo == 1:
        return ppt()

menu()