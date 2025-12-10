import math
sen = float(input("Digite o angulo que voce deseja:"))
s = math.sin(math.radians(sen))
c = math.cos(math.radians(sen))
t = math.tan(math.radians(sen))
print ("O angulo de {} tem o SENO de {:.2f}".format(sen,s))
print ("O angulo de {} tem o COSSENO de {:.2f}".format(sen,c))
print ("O angulo de {} tem a TANGENTE de {:.2f}".format(sen,t))