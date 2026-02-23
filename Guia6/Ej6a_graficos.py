import numpy as np
import matplotlib.pyplot as plt

dir = "C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia6"
file = open(dir + "/Datos_Red.txt")
file2 = open(dir + "/Datos_Red_Inicial.txt")
file3 = open(dir + "/Datos_tiempos.txt")
file4 = open(dir + "/Datos_energias.txt")
file5 = open(dir + "/Datos_magnetizacion.txt")

N = 32

Red = np.array([])
Red = np.loadtxt(file, delimiter=',')

Red_Inic = np.array([])
Red_Inic = np.loadtxt(file2, delimiter=',')

Red_verdadera = np.zeros((N,N))
Red_Inicial_verdadera = np.zeros((N,N))

Tiempos = np.array([])
Tiempos = np.loadtxt(file3,delimiter=',')

Energias = np.array([])
Energias = np.loadtxt(file4,delimiter=',')

Magnetizaciones = np.array([])
Magnetizaciones = np.loadtxt(file5,delimiter=',')

for i in range(N):
    for j in range(N):
        Red_Inicial_verdadera[i,j] = Red_Inic[i*N+j]

for i in range(N):
    for j in range(N):
        Red_verdadera[i,j] = Red[i*N+j]


fig, ax = plt.subplots()
cmap = plt.cm.rainbow
cmap.set_under('black')
ax.matshow(Red_verdadera, cmap=cmap,vmin=0)

fig, ax2 = plt.subplots()
ax2.matshow(Red_Inicial_verdadera, cmap=cmap,vmin=0)
plt.legend()

fig, ax3 = plt.subplots()
ax3 = plt.plot(Tiempos,Energias/(N*N),label = "Energía/Spin en funcion del tiempo",color = 'blue',lw = 0.5)
plt.legend()

fig, ax4 = plt.subplots()
ax4 = plt.plot(Tiempos,Magnetizaciones,label = "Magnetizacion/Spin en funcion del tiempo",color = 'red',lw = 0.5)

plt.legend()
plt.show()