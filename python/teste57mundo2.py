sexo = str(input("Informe o seu sexo[M:F]: ")).strip().upper()[0]
while sexo not in "MmFf":
    sexo = str(input("Dados invalidos. Por favor, informe seu sexo: ")).strip().upper()[0]
print("Seu {} sexo foi registrado com sucesso!".format(sexo))
