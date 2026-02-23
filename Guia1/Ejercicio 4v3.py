from turtle import left
from matplotlib.transforms import Bbox
import numpy as np
import matplotlib.pyplot as plt

#Parámetros y condiciones iniciales y h
a = 1
b = 3

x0 = 3.5
y0 = 3.0
u0 = np.array([x0,y0])

t0 = 0 #Tiempo inicial
tf = 10 #Tiempo final

h = 0.55

#Definicion de epsilon

eps = 1e-05

#Definicion de las funciones

def F(u):
    x,y = u
    return a - (b+1)*x + x*x*y

def G(u):
    x,y = u
    return b*x - x*x*y

#Generalizacion de RK4 para dos variables
#Como no aparece t explicitamente no la coloco
def RK4(dx,dy,u,h):
    k1 = np.array([dx(u),dy(u)])
    k2 = np.array([dx(u + h/2*k1), dy(u + h/2*k1)])
    k3 = np.array([dx(u + h/2*k2), dy(u + h/2*k2)])
    k4 = np.array([dx(u + h*k3), dy(u + h*k3)])
    return u + h/6 * (k1 + 2*k2 + 2*k3 + k4)

u0 = np.array([x0,y0])
sol = np.array([u0])
pasos = 0
t = t0
tiempo = [t0]

while(t < tf):
    u0 = sol[-1]
    rk = RK4(F,G,u0,h)
    sol=np.append(sol,[rk],axis=0)
    t+=h
    tiempo.append(t)
    pasos +=1

x_list,y_list = sol.T

fig, ax = plt.subplots()
ax.grid("on")
ax.set_xlabel("x")
ax.set_ylabel('y')

ax.plot(x_list,y_list,"o-",color = 'black', label = 'Espacio de fases (x,y) para h fijo')

ax.legend(loc = "upper right")


fig2, ax2 = plt.subplots()
ax2.grid("on")
ax2.set_ylabel("x(t) e y(t)")
ax2.set_xlabel('t')

cte = np.array([0.1]*len(tiempo))

ax2.plot(tiempo,x_list,'o-',color = 'orange', label = 'x(t)')
ax2.plot(tiempo,y_list,'o-',color = 'blue', label = 'y(t)')
ax2.plot(tiempo,cte,'.',color = 'black',label = 'Discretizacion de t')
ax2.legend()

print(pasos)

plt.tight_layout()
plt.show()