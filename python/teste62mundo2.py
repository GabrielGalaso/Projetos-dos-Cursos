n1 = int(input("Primeiro termo: "))
r = int(input("Razão: "))
termo = n1
cont = 1
total = 0
mais = 10
while mais != 0:
    total = total + mais
    while cont <= total:
        print("{} >".format(termo), end=" ")
        termo += r
        cont += 1
    print("Pausa")
    mais = int(input("Quantos termos vc quer mostrar a mais? "))
print("Total de termos mostrados {}".format(total))