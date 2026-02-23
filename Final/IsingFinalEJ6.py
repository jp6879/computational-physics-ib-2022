from asyncio import SubprocessProtocol
from multiprocessing.dummy import Manager
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statistics
dir = "C:/Users/ibadmin/Desktop/ib/FISCOM/Final2/"

Temp = [2.5, 2.4975, 2.495, 2.4925, 2.49, 2.4875, 2.485, 2.4825, 2.48, 2.4775, 2.475, 2.4725, 2.47, 2.4675, 2.465, 2.4625, 2.46, 2.4575, 2.455, 2.4525, 2.45, 2.4475, 2.445, 2.4425, 2.44, 2.4375, 2.435, 2.4325, 2.43, 2.4275, 2.425, 2.4225, 2.42, 2.4175, 2.415, 2.4125, 2.41, 2.4075, 2.405, 2.4025, 2.4, 2.3975, 2.395, 2.3925, 2.39, 2.3875, 2.385, 2.3825, 2.38, 2.3775, 2.375, 2.3725, 2.37, 2.3675, 2.365, 2.3625, 2.36, 2.3575, 2.355, 2.3525, 2.35, 2.3475, 2.345, 2.3425, 2.34, 2.3375, 2.335, 2.3325, 2.33, 2.3275, 2.325, 2.3225, 2.32, 2.3175, 2.315, 2.3125, 2.31, 2.3075, 2.305, 2.3025,
        2.3, 2.2975, 2.295, 2.2925, 2.29, 2.2875, 2.285, 2.2825, 2.28, 2.2775, 2.275, 2.2725, 2.27, 2.2675, 2.265, 2.2625, 2.26, 2.2575, 2.255, 2.2525, 2.25, 2.2475, 2.245, 2.2425, 2.24, 2.2375, 2.235, 2.2325, 2.23, 2.2275, 2.225, 2.2225, 2.22, 2.2175, 2.215, 2.2125, 2.21, 2.2075, 2.205, 2.2025, 2.2, 2.1975, 2.195, 2.1925, 2.19, 2.1875, 2.185, 2.1825, 2.18, 2.1775, 2.175, 2.1725, 2.17, 2.1675, 2.165, 2.1625, 2.16, 2.1575, 2.155, 2.1525, 2.15, 2.1475, 2.145, 2.1425, 2.14, 2.1375, 2.135, 2.1325, 2.13, 2.1275, 2.125, 2.1225, 2.12, 2.1175, 2.115, 2.1125, 2.11, 2.1075, 2.105, 2.1025, 2.1]

df = pd.read_csv(dir + "/DatosEj6-T-2,5-L-10.txt", delimiter="\t")

MagnetizPS = df["MagnetizPS"].values


P, m = np.histogram(MagnetizPS, bins=99, density=True)
x = np.linspace(-1, 1, 99)
Fl = -2.5 * np.log(P)

Datos = {"P": P, "x": x}

DF = pd.DataFrame(Datos)

DF.to_clipboard()

plt.hist(MagnetizPS, bins=99, density=True)
plt.show()
plt.plot(x, Fl)
plt.show()


"""
for t in Temp:
    Actual = df.loc[df["Temperatura"] == t]
    Magnetiz = Actual["Magnetiz"].values / N
    MagnetizMedia.append(np.mean(Magnetiz))
    Suceptib.append(N * (np.mean(Magnetiz**2) - np.mean(Magnetiz)**2)/t)

Datos = {'MagnetizMed': MagnetizMedia,
         'X': Suceptib}

DATAFRAME = pd.DataFrame(Datos)

DATAFRAME.to_clipboard(sep="\t")
"""
