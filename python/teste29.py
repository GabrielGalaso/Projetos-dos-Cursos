n1 = float(input("Qual a velocidade do carro? "))
if n1>80:
    print("Multado!")
    n2 = (n1-80) *7
    print("Vc deve pagar a multa de R${:.2f}".format(n2))
else:
    print("Pode passar!")