import numpy as np
import matplotlib.pyplot as plt
import math
#Numero de iteraciones
N = 10000
#Rango de r
r_range = (2.8,4)
r_list = np.arange(r_range[0],r_range[1],0.01)
Lambda_list = []
#Derivada de f
def fp(x_i,r):
    return math.log(abs(r*(1-2*x_i)))/N
#Inicializacion de la condicion inicial y del vector de la trayectoria
x0 = 0.6
x = np.zeros(N)
#Loop para los valores de r
for r in r_list:
    Lambda = 0
    x[0] = x0
    for n in range(N-1):
        x[n+1] = x[n] * r * (1 - x[n])
    for x_i in x[1000:]:
        Lambda += fp(x_i,r)
    Lambda_list.append(Lambda)

fig, ax = plt.subplots()
ax.grid('on')
ax.set_xlabel('$r$')
ax.set_ylabel('$\lambda$')
ax.plot(r_list,Lambda_list, color = 'orange', label = '$\lambda$ en función de $r$')
ax.legend()
plt.show()