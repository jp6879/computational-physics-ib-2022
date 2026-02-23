import numpy as np
import matplotlib.pyplot as plt

#dx/dt = a - (b+1)*x + x**2 * y
#dy/dt = b*x - x**2 *y

#Parámetros del problema
a = 1
b = 1

#Deficinicion de funcion (dx/dt,dy/dt)

def F(u,t):
    x, y, vx , vy = u
    return np.array([vy, vx, a - (b+1)*x + x**2 *y, b*x - x**2 *y])

def RK4(func,u0,t0,tf,h):
    
    n = int((tf - t0) / h)
    u = np.array((n+1)*[u0])
    t = np.linspace(t0,tf,n+1)
    for i in range(n):
        k1 = h * func(u[i], t[i])    
        k2 = h * func(u[i] + 0.5 * k1, t[i] + 0.5*h)
        k3 = h * func(u[i] + 0.5 * k2, t[i] + 0.5*h)
        k4 = h * func(u[i] + k3, t[i] + h)
        u[i+1] = u[i] + (k1 + 2*(k2 + k3 ) + k4) / 6
    return u, t

u, t  = RK4(F, np.array([1.5, 1.5, 0, 0]) , 0 , 10, 0.1)
x,y, vx,vy  = u.T
plt.plot(x,y)
plt.grid('on')
plt.show()


