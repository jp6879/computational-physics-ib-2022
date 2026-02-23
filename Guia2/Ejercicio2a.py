import numpy as np
import matplotlib.pyplot as plt
import math
import matplotlib.animation as animation
from matplotlib.animation import FuncAnimation

x0 = 0.5
xf = 5
tf = 8

r = 0.5
D = 0.5
L = 0.1

dx = 0.01
dt = 0.01

N = int(tf/dt)
J = int(xf/dx)

x_list = np.arange(0,xf,dx)

def Fi(x):
    return (1./2.) * (1. - math.erf((x - x0)/(L)))

def FTCS(u,n,j):
    return u[n,j] + (D*dt/(dx**2)) *(u[n,j+1] - 2 * u[n,j] + u[n,j-1])

u = np.zeros((N,J))

for j in range(J):
    u[0,j] = Fi(j*dx)

for n in range(N-1):
    for j in range(J-1):
        u[n+1,j] = FTCS(u,n,j) + dt*(r * u[n,j] * (1 - u[n,j]))

    if(n*dt == 1 or n*dt == 2 or n*dt == 3 or n*dt == 4 or n*dt == 5 or n*dt == 6 or n*dt == 7 or n*dt == 8):
        fig, ax = plt.subplots()
        ax.grid("on")
        ax.set_xlabel("x")
        ax.set_ylabel('u')
        ax.plot(x_list,u[n,:],color = 'blue')
        plt.show()

def plotwave(u_k, k):
    # Clear the current plot figure
    plt.clf()

    plt.title(f"t = {k*dt}")
    plt.xlabel("x")
    plt.ylabel("u")

    # This is to plot u_k (u at time-step k)
    plt.plot(u_k,color = 'orange')

    return plt


def animate(k):
    plotwave(u[k,:], k)

anim = animation.FuncAnimation(plt.figure(), animate, interval=1, frames=N, repeat=False)
anim.save("sol.gif")

#fig, ax = plt.subplots()
#ax.grid("on")
#ax.set_xlabel("x")
#ax.set_ylabel('u')
#ax.plot(x_list,u,color = 'blue')
