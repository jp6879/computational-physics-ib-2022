import numpy as np
import matplotlib.pyplot as plt
import random

Du = 2.8e-4
Dv = 5e-3
a = -0.005
b = 1
tau = 0.1

def G1(u,v):
    return u - u**3 - v + a

def G2(u,v):
    return b*(u-v)

L = 100

deltaxy = 2./L
deltat = 0.001

N = 9/deltat
N = int(N)

u = np.random.rand(N,L,L)
v = np.random.rand(N,L,L)

def FTCS(vec,D,n,i,j):
    return vec[n,i,j] + D * deltat * ((vec[n,i+1,j] - 2*vec[n,i,j] + vec[n,i-1,j])/(deltaxy**2) + (vec[n,i,j+1] - 2*vec[n,i,j] + vec[n,i,j-1])/(deltaxy**2))

for n in range(N-1):
    for i in range(1,L-1):
        for j in range(1,L-1):
            u[n+1,i,j] = FTCS(u,Du,n,i,j) + deltat * G1(u[n,i,j],v[n,i,j])
            v[n+1,i,j] = FTCS(v,Dv,n,i,j) + (deltat * G2(u[n,i,j],v[n,i,j]))/tau

    v[n+1,0,:] = v[n+1,1,:]
    v[n+1,-1,:] = v[n+1,-2,:]
    v[n+1,:,0] = v[n+1,:,1]
    v[n+1,:,-1] = v[n+1,:,-2]

    u[n+1,0,:] = u[n+1,1,:]
    u[n+1,-1,:] = u[n+1,-2,:]
    u[n+1,:,0] = u[n+1,:,1]
    u[n+1,:,-1] = u[n+1,:,-2]

ucpy = u[-1,1:L,1:L]

fig = plt.figure()
ax = fig.add_subplot()
im = ax.imshow(ucpy, cmap = plt.cm.copper,interpolation='bilinear')
fig,axes = plt.subplots(1,1,figsize = (8,8))
plt.show()
