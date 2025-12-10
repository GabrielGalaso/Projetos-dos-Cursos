n1 = float(input("Primeiro segmento:"))
n2 = float(input("Segundo segmento:"))
n3 = float(input("Terceiro segmento:"))
if n1 <n2 +n3 and n2 <n1 + n3 and n3 < n1 + n2:
    print("Os seguimentos podem formar triangulo")
else:
    print("OS seguimentos nao podem formar triangulo")