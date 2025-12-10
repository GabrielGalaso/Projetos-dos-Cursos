n1 = float(input("Qual é o seu peso? (kg) "))
n2 = float(input("Qual é a sua altura? (m) "))
imc = n1/n2**2
print("O imc dessa pessoa é de {:.1f}".format(imc))
if imc < 18.5:
    print("Abaixo do peso")
elif imc >= 18.5 and imc < 25:
    print("Peso ideal")
elif imc >= 25 and imc < 30:
    print("Sobrepeso")
elif imc >=30 and imc < 40:
    print("Obesidade")
else:
    print("Obesidade absurda")