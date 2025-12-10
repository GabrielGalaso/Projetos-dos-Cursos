n1 = float(input("Qual é o salário do funcionário? R$"))
if n1<=1250:
    print("Quem ganhava \033[4;30;42mR${}\033[m".format(n1))
    n2 = n1+(n1*15/100)
    print("Agora vai passar a ganhar R${:.2f}".format(n2))
else:
    print("Quem ganhava \033[1;30;41mR${}\033[m".format(n1))
    n3 = n1+(n1*10/100)
    print("Agora vai passar a ganhar R${:.2f}".format(n3))