import numpy as np
import matplotlib.pyplot as plt

dado = (np.loadtxt('apples_ts.csv', delimiter=',', usecols=np.arange(1,88,1)))

dado_transposto = dado.T

datas = dado_transposto[:,0]
datas = np.arange(1,88,1)

precos = dado_transposto[:, 1:6]

Moscow = precos[:,0]
Kaliningrad = precos[:,1]
Petersburg = precos[:,2]
Krasnodar = precos[:,3]
Ekaterinburg = precos[:,4]


Moscow_ano1 = Moscow[0:12]
Moscow_ano2 = Moscow[13:25]
Moscow_ano3 = Moscow[25:37]
Moscow_ano4 = Moscow[37:49]

print(np.array_equal(Moscow_ano3, Moscow_ano4))

plt.plot(np.arange(1,13,1), Moscow_ano1)
plt.plot(np.arange(1,13,1), Moscow_ano2)
plt.plot(np.arange(1,13,1), Moscow_ano3)
plt.plot(np.arange(1,13,1), Moscow_ano4)
plt.legend(['ano1', 'ano2', 'ano3', 'ano4']) 



Kaliningrad[4] = np.mean([Kaliningrad[3],Kaliningrad[5]])


np.random.randint(low=40,high=100,size=100)

np.random.uniform(low=0.10,high=0.90,size=100)

plt.show()

np.savetxt('dados.csv', dado_transposto)