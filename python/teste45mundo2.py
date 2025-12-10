from random import randint
itens = ("Pedra", "Papel", "Tesoura")
computador = randint(0,2)
jogador = int(input(''' Suas opções:
[ 0 ] PEDRA
[ 1 ] PAPEL
[ 2 ] TESOURA 
Qual é a sua jogada? '''))
print("Computador jogou {}".format(itens[computador]))
print("Jogador jogou {}".format(itens[jogador]))
if computador == 0:
    if jogador == 0:
        print("Empate")   
    elif jogador == 1:
        print("Jogador vence")
    elif jogador == 2:
        print("Computador Vence")
    else:
        print("Jogada invalida!")
elif computador == 1:
    if jogador == 0:
        print("Computador vence")
    elif jogador == 1:
        print("Empate")
    elif jogador ==2:
        print("Jogador vence")
    else:
        print("Jogada invalida")
elif computador == 2:
    if jogador == 0:
        print("Jogador vence")
    elif jogador == 1:
        print("Computador vence")
    elif jogador == 2:
        print("Empate")
    else:
        print("Jogada invalida")