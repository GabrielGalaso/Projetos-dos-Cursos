soma = 0
cont = 0
for c in range(1,7):
    n1 = int(input("Digite o {} valor: ".format(c)))
    if n1 % 2 ==0:
        soma = soma +c 
        cont = cont +1
print("Vc informou {} números PARES e a soma foi {}".format(cont,soma))