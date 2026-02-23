import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

dir = "C:/Users/ibadmin/Desktop/ib/FISCOM/Final2/EJ2"
df = pd.read_csv(dir + "/NDatosEj2_T-4.8_L-10.txt", delimiter="\t")

m = abs(df["MagnetizPS"].values)
msquare = m**2

mean = np.mean(m)
var = np.mean(msquare) - mean**2

e = df["EnergiaPS"].values
esquare = e**2
emean = np.mean(e)
evar = np.mean(esquare) - emean**2


times = np.arange(len(m))

Cm = np.zeros(len(m))
Ce = np.zeros(len(e))

for t in times:
    A = []
    B = []
    for t0 in times:
        if(t+t0 < len(m)):
            A.append(m[t+t0]*m[t0])
            B.append(e[t+t0]*e[t0])

    if(t % 1000 == 0):
        print(t)

    Cm[t] = (np.mean(A) - mean**2) / var
    Ce[t] = (np.mean(B) - emean**2) / evar

Datos = {"Tiempo": times,"Correlacion_m" : Cm, "Correlacion_e" : Ce}

DF = pd.DataFrame(Datos)
DF.to_clipboard()