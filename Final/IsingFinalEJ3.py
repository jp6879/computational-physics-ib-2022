import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statistics
dir = "C:/Users/ibadmin/Desktop/ib/FISCOM/Final2"

Temp = [3, 2.95, 2.9, 2.85, 2.8, 2.75, 2.7, 2.65, 2.6, 2.55, 2.5, 2.45, 2.4, 2.35, 2.3, 2.25, 2.2,
        2.15, 2.1, 2.05, 2, 1.95, 1.9, 1.85, 1.8, 1.75, 1.7, 1.65, 1.6, 1.55, 1.5, 1.45, 1.4, 1.35, 1.3]

N = 10*10

df = pd.read_csv(dir + "/DatosEj3_L-10.txt", delimiter="\t")

MagnetizMedia = []
Suceptib = []
Energia = []
Calorespecif = []

for t in Temp:
    Actual = df.loc[df["Temperatura"] == t]
    MagnetizMedia.append(np.mean(abs(Actual["MagnetizPS"].values)))
    Suceptib.append(N*(np.mean(Actual["MagnetizPS"].values**2) -
                    (np.mean(abs(Actual["MagnetizPS"].values)))**2) / t)
    Energia.append(np.mean(Actual["EnergiaPS"].values))
    Calorespecif.append(N*(np.mean(Actual["EnergiaPS"].values**2) -
                    (np.mean(Actual["EnergiaPS"].values))**2) / t**2)

Datos = {'Temperatura' : Temp, 'MagnetizMed' : MagnetizMedia, 'X' : Suceptib, "Energia" : Energia, "C" : Calorespecif}

DATAFRAME = pd.DataFrame(Datos)

DATAFRAME.to_clipboard(sep="\t")


