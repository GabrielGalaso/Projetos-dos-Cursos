n1 = float(input("Qual é a distancia da sua viagem? "))
if n1<=200:
    print("Vc está prestes a começar sua viagem de {}Km".format(n1))
    n2 = n1*0.50
    print("O preço da passagem é R${}".format(n2))
else:
    print("Vc está prestes a começar sua viagem de {}Km".format(n1))
    n3 = n1*0.45
    print("O preço da passagem é R${:.2f}".format(n3))