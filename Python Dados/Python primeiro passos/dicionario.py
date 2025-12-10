cadastro = {
    "matricula":2000168933,
    "dia_de_cadastro": 25,
    "mes_cadastro": 10,
    "turma": "2E"}



print(cadastro.items())

print(cadastro.keys())

print(cadastro.values())



for chaves, valores in cadastro.items():
    print(chaves,valores)