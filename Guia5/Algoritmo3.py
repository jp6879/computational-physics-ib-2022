from __future__ import division
from ast import Div, Pow
from operator import le
from os import cpu_count
from pydoc import render_doc
import turtle
import numpy as np
import matplotlib.pyplot as plt

file = open(r"C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia5/Datos_Grilla_Crudos_5.txt", "r")
red = np.array([])
red = np.loadtxt(file, delimiter=',')
L = 1024
red_verdadera = np.zeros((L, L))

for i in range(L):
    for j in range(L):
        if(red[i*L+j] != 0):
            red_verdadera[i, j] = 255

cajas_contadas = []
resolucion = []

cajas = []


lado_caja = 1

#Metodo box counting
while lado_caja <= L:
    #Division de la red para cada L, toma la red y la divide en vectores de longitud L
    Red_dividida = (red_verdadera.reshape(L//lado_caja, lado_caja, -1, lado_caja).swapaxes(1, 2).reshape(-1, lado_caja, lado_caja))
    cnt = 0
    #Recorre la red con los vectores dentro
    for i in range(len(Red_dividida)):
        for j in range(len(Red_dividida[i])):
            #Si estos vectores tienen algún valor distinto de 0 cuento la caja
            if(Red_dividida[i][j].any()):
                cnt += 1
                break
    cajas_contadas.append(cnt)
    resolucion.append(1/lado_caja)
    lado_caja *= 2

for i in range(len(cajas_contadas)):
    print(cajas_contadas[i])

for j in range(len(resolucion)):
    print(resolucion[j])