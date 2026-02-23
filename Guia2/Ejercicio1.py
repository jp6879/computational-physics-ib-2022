import numpy as np
import matplotlib.pyplot as plt
import random

Du = 1
Dv = 100
a = 0.005
b = 10
epsilon = 0.001

L = 100
deltax = 1
deltat = 1E-3

N = 40/deltat
N = int(N)

J = L/deltax
J = int(J)

def G1(u,v):
    return u - u**3 - v + a

def G2(u,v):
    return b*(u-v)

def FTCS(vec,D,n,j):
    return vec[n,j] + deltat/(deltax**2) * D * (vec[n,j+1] - 2. * vec[n,j] + vec[n,j-1])


u = np.zeros((N,J+2))
v = np.zeros((N,J+2))

for j in range(J+2):
    u[0,j] = a**(1/3) + epsilon * (2 * random.random() -1)
    v[0,j] = a**(1/3) + epsilon * (2 * random.random() -1)

v[0,0] = v[0,J-1]
v[0,J] = v[0,1]
v[0,J+1] = v[0,2]

u[0,0] = u[0,J-1]
u[0,J] = u[0,1]
u[0,J+1] = u[0,2]

for n in range(N-1):
    for j in range(1,J):
        u[n+1,j] = u[n,j] + deltat/(deltax**2) * Du * (u[n,j+1] - 2. * u[n,j] + u[n,j-1]) + deltat * G1(u[n,j],v[n,j])
        v[n+1,j] = v[n,j] + deltat/(deltax**2) * Dv * (v[n,j+1] - 2. * v[n,j] + v[n,j-1]) + deltat * G2(u[n,j],v[n,j])

        u[n+1,0] = u[n+1,J-1]
        u[n+1,J] = u[n+1,1]
        u[n+1,J+1] = u[n+1,2]
        v[n+1,0] = v[n+1,J-1]
        v[n+1,J] = v[n+1,1]
        v[n+1,J+1] = v[n+1,2]

x_list = np.arange(0,J+2*deltax,deltax)

fig, ax = plt.subplots()
ax.grid("on")
ax.set_xlabel("x")
ax.set_ylabel('u y v')

ax.plot(x_list,u[-1],color = 'blue')
ax.plot(x_list,v[-1],color = 'orange')

plt.tight_layout()
plt.show()

