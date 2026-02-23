from random import random
from turtle import Turtle
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import sys
import os

N = 300
IterM = 10000

class PV(object):
    def __init__(self):
        self.visited = False
        self.value = 255
    def modify(self,value,visited):
        self.value = value
        self.visited = visited

red = np.ndarray((N,N),dtype=np.object)

for i in range(N):
    for j in range(N):
        red[i,j] = PV()

for i in range(N):
    for j in range(N):
        if(int.from_bytes(os.urandom(8), byteorder="big") / ((1 << 64) - 1) > 0.5):
            red[i,j].value = 150
        else:
            red[i,j].value = 100


xi = np.random.randint(0,N)
yi = np.random.randint(0,N)

red[yi,xi].modify(0,True)

def In(i,j):
    if(i < N and j < N):
        return True
    else:
        return False

def OutY(i,j):
    if (i >= N):
        return True
    else:
        return False

def OutX(i,j):
    if (j >= N):
        return True
    else:
        return False

data = []
def Hormiga(y,x,yi,xi):
        if (In(y,x)):
            #Hormiga dentro de los limites
            if(red[y,x].visited == False): #Casilla no visitada
                if(red[y,x].value == 150):
                    #Es de color blanco
                    red[y,x].value = 0
                    red[y,x].visited = True
                    #Lo visita y lo pone negro
                    #Dio una paso a la derecha
                    if (y == yi and x == xi+1):
                        #Se mueve hacia abajo
                        Hormiga(y+1,x,y,x)
                    #Dio un paso a la izquierda
                    if (y == yi and x == xi-1):
                        #Se mueve hacia arriba
                        Hormiga(y-1,x,y,x)
                    #Dio un paso hacia arriba
                    if (x == xi and y == yi-1):
                        #Se mueve a la derecha
                        Hormiga(y,x+1,y,x)
                    #Dio un paso hacia abajo
                    if (x == xi and y == yi+1):
                        #Se mueve hacia la izquierda
                        Hormiga(y,x-1,y,x)
    
                if(red[y,x].value == 100):
                    #Es de color negro
                    red[y,x].value = 255
                    red[y,x].visited = True
                    #La visita y la pone en blanco
                    #Dio un paso a la derecha
                    if (y == yi and x == xi+1):
                        #Se mueve hacia arriba
                        Hormiga(y-1,x,y,x)
                    #Dio un paso a la izquierda
                    if (y == yi and x == xi-1):
                        #Se mueve hacia abajo
                        Hormiga(y+1,x,y,x)
                    #Dio un paso hacia arriba
                    if (x == xi and y == yi-1):
                        #Se mueve hacia la izquierda
                        Hormiga(y,x-1,y,x)
                    #Dio un paso hacia abajo
                    if (x == xi and y == yi+1):
                        #Se mueve hacia la derecha
                        Hormiga(y,x+1,y,x)
            
            else: #Casilla visitada, fin del programa
                for i in range(N):
                    for j in range(N):
                        data.append(red[i,j].value)
                im  = Image.new("L",(N,N))
                im.putdata(data)
                im.save("EJ4.png")
                sys.exit(0)
            """
                for i in range(N):
                    for j in range(N):
                        if(red[i,j].value == 255):
                            print('#',end='')
                        else:
                            print(' ',end='')
                    print('')
                sys.exit(0)
            """

        if(OutY(y,x) == True):#Casilla fuera de los límites del alto
            if(red[y%N,x].visited == False):#Casilla no visitada
                if(red[y%N,x].value == 150):
                    #La casilla es de color blanco, la pinto de negro y visito
                    red[y%N,x].value = 0
                    red[y%N,x].visited = True
                    #Dio un paso hacia abajo
                    if (x == xi and y%N == N%yi-1):
                        #Se mueve hacia la izquierda
                        Hormiga(y%N,x-1,y%N,x)
                    #if(x == xi and y%N == N%yi+1):
                    #   Hormiga(y%N,x+1,y%N,x)
                if(red[y%N,x].value == 100):
                    #La casilla es de color negro, la pinto de blanco y visito
                    red[y%N,x].value = 255
                    red[y%N,x].visited = True
                    #Dio un paso hacia abajo
                    if(x == xi and y%N == N%yi-1):
                        #Se mueve hacia la derecha
                        Hormiga(y%N,x+1,y%N,x)
                    #if(x == xi and y%N == N%yi+1):
                    #   Hormiga(y%N,x+1,y%N,x)
            else: #Casilla visitada, fin del programa
                for i in range(N):
                    for j in range(N):
                        np.append(data,red[i,j].value)
                im  = Image.new("L",(N,N))
                im.putdata(data)
                im.save("EJ4.png")
                sys.exit(0)
            """
                for i in range(N):
                    for j in range(N):
                        if(red[i,j].value == 255):
                            print('#',end='')
                        else:
                            print(' ',end='')
                    print('')
                sys.exit(0)
            """

        if(OutX(y,x) == True):#Casilla fuera de los límites del ancho
            if(red[y,x%N].visited == False):#Casilla no visitada
                if(red[y,x%N].value == 150):
                    #La casilla es de color blanco, la pinto de negro y visito
                    red[y,x%N].value = 0
                    red[y,x%N].visited = True
                    #Dio un paso hacia la derecha
                    if (y == yi and x%N == N%xi-1):
                        #Se mueve hacia abajo
                        Hormiga(y-1,x%N,y,x%N)
                    #if (y == yi and x%N == N%xi-1):
                    #   Hormiga(y+1,x%N,y,x%N)
                if(red[y,x%N].value == 100):
                    #La casilla es de color negro, la pinto de blanco y visito
                    red[y,x%N].value = 255
                    red[y,x%N].visited = True
                    #Dio un paso hacia la derecha
                    if (y == yi and x%N == N%xi-1):
                        #Se mueve hacia arriba
                        Hormiga(y-1,x%N,y,x%N)
                    #if (y == yi and x == N%xi-1):
                    #   Hormiga(y+1,x%N,y,x%N)
            else: #Casilla visitada, fin del programa
                for i in range(N):
                    for j in range(N):
                        np.append(data,red[i,j].value)
                im  = Image.new("L",(N,N))
                im.putdata(data)
                im.save("EJ4.png")
                sys.exit(0)
            """
                for i in range(N):
                    for j in range(N):
                        if(red[i,j].value == 255):
                            print('#',end='')
                        else:
                            print(' ',end='')
                    print('')
                sys.exit(0)
            """

for _ in range(IterM):
    Hormiga(yi+1,xi,yi,xi)


