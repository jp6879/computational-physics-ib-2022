from asyncio import ensure_future
from cProfile import label
from itertools import count
from multiprocessing.dummy import Manager
from operator import delitem
import readline
from statistics import fmean, mean
from turtle import color
import numpy as np
import matplotlib.pyplot as plt
import shlex
import statistics
N = 32
N_Ensemble = 100

dir = "C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia6"
FMagnet = open(dir + "/Ens_Magnets.txt")
FTemps = open(dir + "/Ens_Temperatura.txt")

Magnetizacion = np.zeros((35,N_Ensemble))
Temperaturas = np.zeros((35,N_Ensemble))

for i in range(35):
    FloatL = []
    Line = FMagnet.readline()
    Line = shlex.split(Line)
    for L in Line:
        FloatL.append(float(L))
    Magnetizacion[i] = FloatL
    FloatL = []
    Line = FTemps.readline()
    Line = shlex.split(Line)
    for L in Line:
        Fl = float(L)
    for _ in range(N_Ensemble):
        FloatL.append(Fl)
    Temperaturas[i] = FloatL

fix, ax = plt.subplots()

for i in range(35):
    ax.scatter(Temperaturas[i,:],Magnetizacion[i,:]/float(N*N),color = 'Blue',marker= 'D',s = 0.6)
ax.set_xlabel('Temperaturas')
ax.set_ylabel('Magnetizacion/Spin')
plt.show()

Magnetizacion = abs(Magnetizacion)/(float(N*N))

MagnetizacionAbs = []
Errors = []
for M in Magnetizacion[0:35,]:
    MagnetizacionAbs.append(np.mean(M))
    Errors.append(np.std(M))
Temperaturas = np.linspace(3,1.3,35)

plt.errorbar(Temperaturas,MagnetizacionAbs,yerr = Errors,marker = 'D',label = 'Magnetizacion absoulta vs Temp',color='Red')
plt.xlabel('Temperaturas')
plt.ylabel('$<|m|>$')
plt.legend()
plt.show()