import random 
print('''Sou seu computador...
Acabei de pensar em um número entre 0 e 10.
Será que você consegue adivinhar qual foi?''')
num = random.randint(0,10)
palpites = 0
n1 = int(input("Qual o seu palpite? "))
while n1 != num:
    n1 = int(input("Mais... Tente mais uma vez. Qual é o seu palpite? "))
    palpites +=1
print("Acertou! Meu número era o {}".format(num))