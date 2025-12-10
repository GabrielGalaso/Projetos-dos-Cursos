n1 = int(input("\033[35;43mDigite um numero:\033[m"))
n2 = int(input("\033[4;34;46mDigite mais um numero:\033[m"))
s = n1+n2
print ("A soma entre \033[1;31m{0}\033[m e \033[1;32m{1}\033[m vale \033[1;33m{2}\033m".format(n1, n2, s))
