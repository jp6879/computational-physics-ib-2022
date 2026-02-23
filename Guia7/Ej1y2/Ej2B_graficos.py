from mailbox import linesep
import string
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

dir = "C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia7"

df = pd.read_csv(dir + "/datosE2bi.txt", delimiter="\t")
Tiempo = df["Tiempo"].values
Posicion = df["Posicion"].values
Velocidad = df["Velocidad"].values

df2 = pd.read_csv(dir + "/datosE2bi_dif.txt",delimiter="\t")
Posicion_dif = df2["Posicion"].values
Velocidad_dif = df2["Velocidad"].values
Dist_Trayect = np.sqrt((Posicion - Posicion_dif)**2 + (Velocidad-Velocidad_dif)**2)

plt.plot(Tiempo, Posicion, label='$x(t)$')
plt.plot(Tiempo,Posicion_dif, label='$x(t)+x^{\prime}(t)$')
plt.ylabel('$x(t)$')
plt.xlabel('$t$')
plt.legend()
plt.show()

plt.plot(Tiempo,Dist_Trayect,label='$x^{\prime}(t)$')
plt.ylabel('$d(t)$')
plt.xlabel('t')
plt.legend()
plt.show()

