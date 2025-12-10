from datetime import date
atual = date.today().year
totmaior = 0
totmenor = 0
for c in range(1,8):
    n1 = int(input("Em que ano a {}º pessoa nasceu? ".format(c)))
    idade = atual - n1
    if idade >= 21:
        totmaior +=1
    else:
        totmenor +=1
print("Ao todo tivemos {} pessoas maiores de idade".format(totmaior))
print("Ao todo tivemos {} pessoas menores de idade".format(totmenor))
