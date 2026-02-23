import numpy as np
import matplotlib.pyplot as plt

dir = "C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia7"

Posiciones = np.array([])
Velocidades = np.array([])
Tiempos = np.array([])

Posiciones = np.loadtxt(dir + "/datos_posicionesE2ii.txt",delimiter=",")
Velocidades = np.loadtxt(dir + "/datos_velocidadesE2ii.txt",delimiter=",")
Tiempos = np.loadtxt(dir + "/datos_tiemposE2ii.txt",delimiter=",")

plt.plot(Tiempos,Posiciones,color='Orange',label='Posicion respecto al tiempo')
plt.xlabel('$t$')
plt.ylabel('$x(t)$')
plt.legend()
plt.show()