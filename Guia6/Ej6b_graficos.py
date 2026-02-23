import numpy as np
import matplotlib.pyplot as plt

dir = "C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia6"
Ft_frio = open(dir + "/Datos_tiempos_frio.txt")
FE_frio = open(dir + "/Datos_energias_frio.txt")
FM_frio = open(dir + "/Datos_magnetizacion_frio.txt")

Ft_intermed = open(dir + "/Datos_tiempos_intermed.txt")
FE_intermed = open(dir + "/Datos_energias_intermed.txt")
FM_intermed = open(dir + "/Datos_magnetizacion_intermed.txt")

Ft_caliente = open(dir + "/Datos_tiempos_caliente.txt")
FE_caliente = open(dir + "/Datos_energias_caliente.txt")
FM_caliente = open(dir + "/Datos_magnetizacion_caliente.txt")

N = 32

#Carga datos Frio
t_frio = np.array([])
t_frio = np.loadtxt(Ft_frio,delimiter=',')

E_frio = np.array([])
E_frio = np.loadtxt(FE_frio,delimiter=',')

M_frio = np.array([])
M_frio = np.loadtxt(FM_frio,delimiter=',')

#Carga datos intermed
t_intermed = np.array([])
t_intermed = np.loadtxt(Ft_intermed,delimiter=',')

E_intermed = np.array([])
E_intermed = np.loadtxt(FE_intermed,delimiter=',')

M_intermed = np.array([])
M_intermed = np.loadtxt(FM_intermed,delimiter=',')

#Carga datos caliente
t_caliente = np.array([])
t_caliente = np.loadtxt(Ft_caliente,delimiter=',')

E_caliente = np.array([])
E_caliente = np.loadtxt(FE_caliente,delimiter=',')

M_caliente = np.array([])
M_caliente = np.loadtxt(FM_caliente,delimiter=',')

fig, ax = plt.subplots()
ax = plt.plot(t_frio,E_frio/(N*N),label = "T = 1.5",color = 'blue',lw = 0.5)
ax = plt.plot(t_intermed,E_intermed/(N*N),label = "T = 2.35",color = 'orange',lw = 0.5)
ax = plt.plot(t_caliente,E_caliente/(N*N),label = "T = 5",color = 'red',lw = 0.5)
plt.title('Energía/Spin para distintas temperatruas')
plt.legend()

fig, ax2 = plt.subplots()
ax2 = plt.plot(t_frio,M_frio/N,label = "T = 1.5",color = 'blue',lw = 0.5)
ax2 = plt.plot(t_intermed,M_intermed/N,label = "T = 2.35",color = 'orange',lw = 0.5)
ax2 = plt.plot(t_caliente,M_caliente/N,label = "T = 5",color = 'red',lw = 0.5)
plt.title('Magnetizacion/Spin para distintas temperatruas')

plt.legend()
plt.show()