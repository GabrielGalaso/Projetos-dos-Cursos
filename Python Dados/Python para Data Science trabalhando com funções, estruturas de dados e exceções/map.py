notas = [9.0, 9.0, 5.0, 7.0]
qualitativo = 0.5

notas_atualizadas = map(lambda x: x + qualitativo, notas)

print(list(notas_atualizadas))