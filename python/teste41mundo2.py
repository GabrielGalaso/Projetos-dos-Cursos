from datetime import date
atual = date.today().year
n1 = int(input("Ano de nascimento: "))
idade = atual - n1
print("O atleta tem {} anos".format(idade))
if idade <= 9:
    print("Classificação: MIRIM")
elif  idade <=14:
    print("Classificação: INFANTIL")
elif idade <=19:
    print("Classificação: JUNIOR")
elif idade <=20:
    print("Classificação: SENIOR")
else:
    print("Classificação MASTER")