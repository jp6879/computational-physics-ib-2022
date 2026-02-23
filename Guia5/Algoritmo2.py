import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

#Obtencion de la dimension mediante circulos concentricos
file = open(
    r"C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia5/Datos_Grilla_Crudos_5.txt", "r")
red = np.array([])
red = np.loadtxt(file, delimiter=',')
L = 1024
red_verdadera = np.zeros((L, L))

for i in range(L):
    for j in range(L):
        if(red[i*L+j] > 0):
            red_verdadera[i, j] = red[i*L+j]

R = 0

Xc = L/2
Yc = L/2
Masa = []
Radios = []
#Para distintos radios recorrer toda la grilla y contar las partículas dentro
while(R**2 < Xc**2 + Yc**2):
    R += 10
    Radios.append(R)
    m = 0
    for i in range(L):
        for j in range(L):
            if((R**2 > (i - Yc)**2 + (j - Xc)**2) and red_verdadera[i, j] != 0):
                m += 1
    Masa.append(m)
    #Si se encueran la mayoria de las partículas terminar (hay 19001)
    if(m >= 19000):
        break


for i in range(len(Masa)):
    print(Masa[i])

print('\n')
