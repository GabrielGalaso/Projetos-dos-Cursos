nome = str(input("Qual o seu nome? ")).strip()
if "Gabriel":
    print("Que nome bonito hein".format("GABRIEL" in nome.upper()))
elif nome == "Sara" or nome == "Joao":
    print("Seu nome é bem popular")
else:
    ("Seu nome é bem normal")
print("Tenha um bom dia {}".format(nome))