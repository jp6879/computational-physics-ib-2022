from __future__ import print_function
from cProfile import label
import string
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import itertools

from scipy.optimize import curve_fit
from scipy.stats import norm

#Graficación de los resultados

dir = "C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia7"
df = pd.read_csv(dir + "/DatosEj3.txt", delimiter="\t")
dfE = pd.read_csv(dir + "/DatosEj3Energias.txt", delimiter="\t")

Nc = 30
N = Nc*Nc
atomos = []
Ek = dfE["Ek"].values
Ep = dfE["Ep"].values
E = []
Tiempos = df.loc[df["N_Atomo"] == 0]["Tiempo"].values

for k, p in zip(Ek, Ep):
    E.append(k+p)

plt.plot(Tiempos, Ek, label="Energía cinética")
plt.plot(Tiempos, Ep, label="Energía potencial")
plt.plot(Tiempos, E, label="Energía Total")
plt.xlabel("$t$",fontsize=16)
plt.ylabel("Energías",fontsize=16)
plt.legend(fontsize=12) 
plt.show()

Vxs = df.loc[df["Tiempo"] == 9.995]["Momentox"].values
Vys = df.loc[df["Tiempo"] == 9.995]["Momentoy"].values
V = []

for vx,vy in zip(Vxs,Vys):
    V.append(np.sqrt(vx**2+vy**2))

plt.hist(V,21,label=f"Histograma a tiempo 9.995 del $V$",histtype='step',density=True)
plt.xlabel("Velocidades",fontsize=16)
plt.ylabel("Ocurrencias",fontsize=16)
xmin, xmax = plt.xlim()
x = np.linspace(0, xmax, 900)
def MB(v,A,beta):
    y = A*v*np.exp((-beta*v**2)/(2.0))
    return y
plt.plot(x, MB(x,0.9,0.904), '-', label="Aproximación con distribución Maxwell-Boltzmann")
plt.legend(fontsize=12)
plt.show()

for t in Tiempos:
    if(t == 0):
        Vxs = df.loc[df["Tiempo"] == t]["Momentox"].values
        Vys = df.loc[df["Tiempo"] == t]["Momentoy"].values
        V = np.concatenate((Vxs, Vys), axis=0)
        half = np.full(len(V), 0.5)
        plt.hist(
            Vxs, 21, label=f"Histograma a tiempo {t} de $V_x$", histtype='step')
        plt.hist(
            Vys, 21, label=f"Histograma a tiempo {t} de $V_y$", histtype='step')
        plt.hist(
            V, 21, label=f"Histograma a tiempo {t} de $V_p$", weights=half, histtype='step')
        plt.xlabel("Velocidades",fontsize=20)
        plt.ylabel("Ocurrencias",fontsize=20)
        plt.legend(fontsize=17)
        plt.show()
    elif(t % 1 == 0):
        Vxs = df.loc[df["Tiempo"] == t]["Momentox"].values
        Vys = df.loc[df["Tiempo"] == t]["Momentoy"].values
        plt.hist(
            Vxs, 21, label=f"Histograma a tiempo {t} de $V_x$", histtype='step')
        plt.hist(
            Vys, 21, label=f"Histograma a tiempo {t} de $V_y$", histtype='step')
        plt.xlabel("Velocidades",fontsize=20)
        plt.ylabel("Ocurrencias",fontsize=20)
        plt.legend(fontsize=17)
        plt.show()

    if(t == 9.995):
        Vxs = df.loc[df["Tiempo"] == t]["Momentox"].values
        Vys = df.loc[df["Tiempo"] == t]["Momentoy"].values
        V = np.concatenate((Vxs, Vys), axis=0)
        half = np.full(len(V), 0.5)
        plt.hist(
            Vxs, 21, label=f"Histograma a tiempo {t} de $V_x$", histtype='step', density=False)
        plt.hist(
            Vys, 21, label=f"Histograma a tiempo {t} de $V_y$", histtype='step', density=False)
        plt.hist(
            V, 21, label=f"Histograma a tiempo {t} de $V_p$", weights=half, histtype='step', density=True)
        plt.xlabel("Velocidades",fontsize=20)
        plt.ylabel("Ocurrencias",fontsize=20)
        plt.legend(fontsize=17)
        xmin, xmax = plt.xlim()
        x = np.linspace(xmin, xmax, 100)
        mu1, std1 = norm.fit(Vxs)
        mu2, std2 = norm.fit(Vys)
        p = norm.pdf(x, mu1, std1)
        l = norm.pdf(x, mu2, std2)
        #plt.plot(x, p, linewidth=2, label="Ajuste Normal sobre las $V_x$")
        #plt.plot(x, l, linewidth=2, label="Ajuste Normal sobre las $V_y$")
        plt.show()

print(mu1, std1, mu2, std2)
