def media(nota_1, nota_2, nota_3):
    calculo = (nota_1 + nota_2 + nota_3) / 3
    print(calculo)

print(media(3, 6, 9))


notas = [9.0, 9.0, 5.0, 7.0]

def media(lista):
    calculo = sum(lista) / len(lista)
    print(calculo)

media(notas)


def media(lista):
    calculo = sum(lista) / len(lista)
    return calculo

resultado = media(notas)

print(resultado)