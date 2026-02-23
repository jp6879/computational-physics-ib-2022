from array import array
from mailbox import linesep
import numpy as np
import matplotlib.pyplot as plt
import math
#Discretizacion de la malla

x0 = 0
xf = 5

t0 = 0
tf = 1

deltax = 0.05
deltat = 0.001

x_list = np.arange(x0,xf,deltax)

N = (tf - t0) / deltat
J = (xf - x0) / deltax
N = int(N)
J = int(J)
D = 1

def F(x):
    return (1./2.) * (1. - math.erf((x - 2.5)/(0.1)))

def FTCS(u,n,j):
    return u[n,j] + (D*deltat)/(deltax**2) * (u[n,j+1] - 2 * u[n,j] + u[n,j-1])

#xarr = np.array([0.0]*int(J))
#u = np.array([xarr]*int(N))

u = np.empty((N,J))
u.fill(0)

x=0

for j in range(int(J)):
    u[0,j] = F(x)
    x+=deltax

u[:,0] = 1
u[:,-1] = 0

for n in range(0,int(N)-1):
    for j in range(1,int(J)-1):
        u[n+1,j] = FTCS(u,n,j)

fig, ax = plt.subplots()
ax.grid("on")
ax.set_xlabel("x")
ax.set_ylabel('u')

ax.plot(x_list,u[0,:],color = 'blue')
ax.plot(x_list,u[100,:],color = 'black')
ax.plot(x_list,u[-1,:],color = 'orange')
plt.tight_layout()
plt.show()
