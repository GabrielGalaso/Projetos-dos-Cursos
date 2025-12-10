
def dividir(a, b):
    if b == 0:
        raise ValueError("Não é possível dividir por zero.")
    return a / b

print(dividir(10, 2))   # 5.0
print(dividir(10, 0))   # Levanta erro: ValueError: Não é possível dividir por zero.
