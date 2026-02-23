import numpy as np
import matplotlib.pyplot as plt

dir = "C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia7"
FPosic = open(dir + "/datos_posicion.txt")
FMoment = open(dir + "/datos_momentos.txt")
FEnerg = open(dir + "/datos_energia.txt")
FTiempos = open(dir + "/datos_tiempo.txt")

Posiciones = np.array([])
Momentos = np.array([])
Energia = np.array([])
Tiempos = np.array([])

Posiciones = np.loadtxt(FPosic,delimiter=',')
Momentos = np.loadtxt(FMoment,delimiter=',')
Energia = np.loadtxt(FEnerg,delimiter=',')
Tiempos = np.loadtxt(FTiempos,delimiter=',')

plt.plot(Posiciones,Momentos,color = 'blue', label = 'Diagrama de fases')
plt.xlabel('x')
plt.ylabel('p')
plt.legend()
plt.show()


plt.plot(Tiempos,Energia,color = 'green', label = 'Energia en funcion del tiempo')
plt.xlabel('t')
plt.ylabel('E')
plt.legend()
plt.show()
