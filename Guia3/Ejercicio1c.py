import numpy as np
import matplotlib.pyplot as plt
#Precision para el espaciado de r
acc = 0.001
#Numero de iteraciones
N = 1000
#Numero puntos a graficar
Numplot = 600
x = np.zeros(N)
#Rango de r
r0 = 0
rf = 4
fig, bifdiag = plt.subplots()
#Inicializacion de la condicion inicial
x[0] = 0.6
for r in np.arange(r0, rf , acc):
    for n in range(N-1):
        x[n+1] = r * x[n] *(1 - x[n])
    
    bifdiag.plot([r] * Numplot , x[N - Numplot:], 'r.', markersize = 0.02)

bifdiag.set_xlabel('$r$')
bifdiag.set_ylabel('x')
bifdiag.set(xlim=(3.54416,3.57490),ylim=(0.46,0.5359))
plt.show()

