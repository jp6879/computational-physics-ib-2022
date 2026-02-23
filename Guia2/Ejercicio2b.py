import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.animation import FuncAnimation
import math

#Parametros de la condicion inicial
L = 0.1
x0 = 0.5

#Parametros de la grilla
xi = 0
xf = 5
dx = 0.01

ti = 0
tf = 8
dt = 0.01

J = int(xf/dx)
N = int(tf/dt)

#Ecuación a resolver du/dt = r*u*(1-u) + D * d^2u/dt^2
#Solucion onda viajera que se mueve con velocidad 2*sqrt(rD)
#Parametros de la ecuacion
r = 0.2
D = 0.2

######################################################

u = np.zeros((N,J))

for j in range(J):
    u[0,j] = (1/2) * (1 - math.erf((j*dx - x0)/(L)))

def FTCS(u,n,j):
    return (D*2*dt/(dx**2)) * (u[n,j+1] - 2*u[n,j] + u[n,j-1])

x_list = np.arange(0,xf,dx)
fig, ax = plt.subplots()
ax.grid("on")
ax.set_xlabel("x")
ax.set_ylabel('u')
ax.plot(x_list,u[0,0:J],color = 'blue')
plt.show()

for n in range(N-1):
    for j in range(J-1):
        u[n+1,j] = u[n-1,j] + 2 * dt * u[n,j] * (1 - u[n,j]) + FTCS(u,n,j)

    if(n*dt == 1 or n*dt == 2 or n*dt == 3 or n*dt == 4 or n*dt == 5 or n*dt == 6 or n*dt == 7 or n*dt == 8):
        fig, ax = plt.subplots()
        ax.grid("on")
        ax.set_xlabel("x")
        ax.set_ylabel('u')
        ax.plot(x_list,u[n,:],color = 'blue')
        plt.show()