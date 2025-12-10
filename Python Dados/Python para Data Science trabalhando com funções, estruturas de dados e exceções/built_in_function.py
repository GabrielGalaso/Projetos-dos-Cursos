notas = {"1 trimestre": 8.5, "2 Trimestre": 9.5, "3 trimestre": 7}

somatoria = sum(notas.values())

qtd_notas = len(notas)

media = somatoria  / qtd_notas

print(round(media,1))

print(somatoria)