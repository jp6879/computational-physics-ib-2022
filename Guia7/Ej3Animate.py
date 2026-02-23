from cProfile import label
import string
from turtle import color
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import itertools
from matplotlib.animation import FuncAnimation
 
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

fig, ax = plt.subplots()

def animate(t):
    ax.clear()
    Xs = df.loc[df["Tiempo"] == t]["Posicionx"].values
    Ys = df.loc[df["Tiempo"] == t]["Posiciony"].values
    ax.scatter(Xs,Ys,color = "red", label = f"Moleculas a tiempo {t}")
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_xlim(0,55)
    ax.set_ylim(0,55)
    plt.legend()

ani = FuncAnimation(fig, animate, frames=Tiempos,
                    interval=0, repeat=False)
plt.show()
plt.close()