n1 = int(input("Quantos dias alugados?"))
n2 = float(input("Quantos Km rodados?"))
s = (n1*60) + (n2*0.15)
print ("O total a pagar é de R${:.2f}".format(s))