nota1 = float(input("Digite a nota do estudante: "))
nota2 = float(input("Digite a nota do estudante: "))
nota3 = float(input("Digite a nota do estudante: "))

media_ponderavel = lambda x, y, z: (x * 3 + y * 2 + z * 5) /10

media_estudante = media_ponderavel(nota1, nota2, nota3)

print(media_estudante)