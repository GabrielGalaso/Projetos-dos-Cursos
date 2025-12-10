import random
n1 = int(input("Em que número eu pensei? "))
num = random.randint(1,5)
if n1 == num:
    print("Parabens está certo")
else:
    print("Errou kkkkk")
    print("Eu pensei no numero {} e não no {}".format(num,n1))
