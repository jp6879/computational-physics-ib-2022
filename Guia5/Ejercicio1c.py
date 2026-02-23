from ast import Div, Pow
from operator import le
from os import cpu_count
import turtle
import numpy as np
import matplotlib.pyplot as plt

file = open(
    r"C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia5/Datos_Grilla_Crudos.txt", "r")
red = np.array([])
red = np.loadtxt(file, delimiter=',')
L = 1024
red_verdadera = np.zeros((L, L))

for i in range(L):
    for j in range(L):
        if(red[i*L+j] != 0):
            red_verdadera[i, j] = 255

dimensions = []
filled_boxes = []

cajas_contadas = []
resolucion = []


def definir_cajas(lado):
    Division_cajas = red_verdadera.reshape(L//lado,lado,-1,lado).swapaxes(1,2).reshape(-1,lado,lado)
    return Division_cajas

lado_caja = 1
while lado_caja != L:
    lado_caja *= 2
    Red_dividida = definir_cajas(lado_caja)
    cnt = 0
    for i in range(len(Red_dividida)):
        for j in range(len(Red_dividida[i])):
            if(Red_dividida[i][j].any()):
                cnt += 1
                break
    cajas_contadas.append(cnt)
    resolucion.append(lado_caja/L)
    


def calculate_fractal_dim():
    size = 1
    while size != L:
        size *= 2
        filled_box = boxcount(size)
        filled_boxes.append(filled_box)
        dimensions.append(size / L)
    return -np.polyfit(np.log(dimensions), np.log(filled_boxes), 1)[0]


def blockshaped(square_size):
    h = L
    return (red_verdadera.reshape(h//square_size, square_size, -1, square_size).swapaxes(1, 2).reshape(-1, square_size, square_size))


def boxcount(size):

    blocked_arrays = blockshaped(size)
    counter = 0

    for i in range(len(blocked_arrays)):
        for j in range(len(blocked_arrays[i])):
            if(blocked_arrays[i][j].any()):
                counter += 1
                break
    return counter


fractal_dim = calculate_fractal_dim()
fig, ax = plt.subplots()
ax = plt.plot(np.log(dimensions), np.log(filled_boxes),
             label='Cajas necesarias vs Longitud de estas',marker='o', linestyle='dashed')

y = np.polyfit(np.log(dimensions[1:len(dimensions)-1]), np.log(filled_boxes[1:len(filled_boxes)-1]), 1)

ax = plt.plot(np.log(dimensions), y[0]*np.log(dimensions) + y[1],
             label='Ajuste realizado', color='red')
plt.title("Fractal Dimension : " + str(fractal_dim))
plt.show()
plt.clf()
