n1 = int(input("Digite um número: "))
tot = 0
for c in range (1, n1+ 1):
    if n1 % c ==0:
        print("\033[33m")
        tot +=1
    else:
        print("\033[31m")
    print("{}".format(c)) 
print("O numero {} foi divisivel {} vezes".format(n1, tot))
if tot ==2:
    print("Por isso ele é primo!")
else:
    print("Por isso ele não é primo!")