n1 = int(input("Primeiro segmento: "))
n2 = int(input("Segundo segmento: "))
n3 = int(input("Terceiro segmento: "))
if n1 < n2 + n3 and n2 < n1 + n3 and n3 < n1 + n2:
    print("Este é um triangulo")
    if n1 == n2 == n3:
        print("É um triangulo equilatero")
    elif n1 != n2 != n3 != n1:
        print("É um triangulo escaleno")
    else:
        print("Triangulo isoceles")
else:
    print("Os segmentos n foram um triangulo.")