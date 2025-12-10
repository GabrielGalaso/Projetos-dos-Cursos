import matplotlib.pyplot as plt
from random import choice


estudantes = ["João", "Maria", "José"]
estudante = choice(estudantes)
print(estudante)
notas = [8.5, 9, 6.5]

plt.bar(x= estudantes, height=notas)

print(plt.show())  