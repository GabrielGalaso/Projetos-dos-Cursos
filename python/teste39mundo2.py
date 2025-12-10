from datetime import date
atual = date.today().year
n1= int(input("Ano de nascimento: "))
idade = atual - n1
print("Quem nasceu em {} tem {} em {}".format(n1, idade, atual))
if idade == 18:
    print("Você tem q se alistar IMEDIATAMENTE!")
elif idade <18:
    saldo = 18 - idade
    print("Você tem que esperar ainda. Ainda faltam {} anos para o alistamento".format(saldo))
elif idade >18:
    saldo = idade - 18 
    print("Você já deveria ter se alistado há {} anos".format(saldo))