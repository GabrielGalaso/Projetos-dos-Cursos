from time import sleep
n1 = int(input("Primeiro valor: "))
n2 = int(input("Segundo valor: "))
op = 0
while op != 5:
    print('''    [ 1 ] Somar
    [ 2 ] Maior
    [ 3 ] Multiplicar
    [ 4 ] novos números
    [ 5 ] sair do programa''')
    op = int(input("Qual é a sua opção: "))
    if op == 1:
        s = n1 + n2
        print("A soma entre os valores {} e {} é {}".format(n1,n2,s))
        
    elif op ==2:
        if n1 > n2:
            print("O primeiro valor é maior que o segundo valor {} > {}.".format(n1,n2))
        elif n1 == n2 or n2 == n1:
            print("Os dois valores são iguais {} = {}".format(n1,n2))
        else:
            print("O segundo valor é maior que o primeiro valor {} > {}.".format(n2,n1))
        
    elif op ==3:
        n = n1*n2
        print("A multiplicação entre os valores é de {}".format(n))
        
    elif op == 4:
        print("Quais são seus novos valores? Digite aqui")
        n1 =int(input("Digite um número: "))
        n2 = int(input("Digite o segundo número: "))
    elif op == 5:
        print("Finalizado!")
    else:
        print("Opção invalida")
    sleep(4)
print("Fim do programa")