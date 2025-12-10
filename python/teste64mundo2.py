num = cont = soma = 0
num= int(input("Digite um numero [999 para parar]: "))
while num != 999:
    soma = soma +num
    cont += 1
    num= int(input("Digite um numero [999 para parar]: "))
print("Você digitou {} números e a soma entre eles foram de {}.".format(cont, soma))    