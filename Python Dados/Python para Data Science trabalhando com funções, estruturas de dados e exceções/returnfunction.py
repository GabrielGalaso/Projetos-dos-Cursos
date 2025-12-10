notas = [9.0, 9.0, 5.0, 7.0]

def boletim(lista):
    media = sum(lista) / len(lista)

    if media >=6:
        situacao = "Aprovado(a)"
    else:
        situacao = "Reprovado(a)"

    return (media, situacao)

media, situacao = boletim(notas)

print(f"O estudante atingiu uma média de {media} e foi {situacao}")