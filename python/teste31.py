n1 = int(input("Que ano quer analisar? Colque 0 para analisar o ano atual: "))

if n1%4 ==0 and n1 %100 != 0 or n1 % 400 ==0:
    print("O ano {} é Bissexto".format(n1))
else:
    print("O ano {} não é Bissexto".format(n1))


