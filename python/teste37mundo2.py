Num = int(input("Digite um número inteiro: "))
print('''Escolha uma das bases para conversão: ")
[ 1 ] converter para BINÁRIO")
[ 2 ] converter para OCTAL")
[ 3 ] converter para HEXADECIMAL''')
Escolha = int(input("Sua opção:"))
if Escolha == 1:
    print("{} convertido para binário é {}".format(Num, bin(Num)))
elif Escolha ==2:
    print("{} convertido para octal é {}".format(Num, oct(Num)))
else:
    print("{} conveido para hexadecimal é {}".format(Num, hex(Num)))