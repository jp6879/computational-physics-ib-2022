from turtle import left
from matplotlib.transforms import Bbox
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os
#Parámetros y condiciones iniciales
a = 1
b = 3
x0 = 3.5
y0 = 4

t0 = 0 #Tiempo inicial
tf = 10 #Tiempo final

#Definicion de las funciones

def F(u):
    x,y = u
    return a - (b+1)*x + x*x*y

def G(u):
    x,y = u
    return b*x - x*x*y

#Lista de los h's a utilizar

h_list = [0.11, 0.13, 0.15, 0.18]

#Generalizacion de RK4 para dos variables
#Como en estas ecuaciones no aparece t explicitamente no la coloco
def RK4(dx,dy,u,h):
    k1 = np.array([dx(u),dy(u)])
    k2 = np.array([dx(u + h/2*k1), dy(u + h/2*k1)])
    k3 = np.array([dx(u + h/2*k2), dy(u + h/2*k2)])
    k4 = np.array([dx(u + h*k3), dy(u + h*k3)])
    return h/6 * (k1 + 2*k2 + 2*k3 + k4)

#Barrido de las h's
x_lists = []
y_lists = []

for h in h_list:
    grilla = np.arange(t0,tf,h)
    #Vector de condiciones iniciales
    u0 = np.array([x0,y0])
    n = len(grilla)
    #Vector de vectores de las variables, tuve que 
    #darle un tamaño antes sino tomaba como un vector de dos dimensiones en vez de un vector de vectores
    u = np.array([u0]*(n+1))

    #Recursion en la grilla
    for t in range(n):
        u[t+1] = u[t] + RK4(F,G,u[t],h)

    #Unpack de las listas de x e y
    xaux_list, yaux_list= u.T
    x_lists.append(xaux_list)
    y_lists.append(yaux_list)
    
fig, ax = plt.subplots()
ax.grid("on")
ax.set_xlabel("x")
ax.set_ylabel('y')

os.path.realpath('.')
data = pd.read_csv('C:\\Users\\ibadmin\\Desktop\\ib\\FISCOM\\Guias\\data2.txt',sep='\t',header=None)
data = pd.DataFrame(data)

import matplotlib.pyplot as plt
x = data[1]
y = data[2]

#plt.plot(x, y,color = 'lightgray', label = "Exacta",linewidth = 10)

colors = ["black","green","red","blue"]



for i in range(len(h_list)):
    plt.plot(x_lists[i],y_lists[i],"o-",color = colors[i], label = ('Espacio de fases (x,y) para h = ',h_list[i]))




plt.legend(loc = "upper right")
plt.tight_layout()
plt.show()


