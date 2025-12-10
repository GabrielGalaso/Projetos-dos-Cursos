n1= float(input("Primeira nota: "))
n2 = float(input("Segunda nota: "))
n3 = (n1+n2) / 2
if n3 >= 7:
    print("Tirando {} e {}, a média do aluno é {}".format(n1,n2,n3))
    print("O aluno está aprovado")
elif n3 == 5 or n3 <= 6.9:
    print("Tirando {} e {}, a média do aluno é {}".format(n1,n2,n3))
    print("O aluno está em recuperação")
elif n3 < 5:
    print("Tirando{} e {}, a média do aluno é {}".format(n1,n2,n3))
    print("Aluno reprovado")