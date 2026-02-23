import numpy as np
import matplotlib.pyplot as plt

t0 = 0
tf = 100

l0 = 1
m = 1
g = 10
k = 10
N = 100000

h = (tf - t0)/ N

r0 = 0.1
th0 = 0.1
pr0 = 0
pth0 = 0

grillat = np.arange(t0,tf,h)

r_actual = r0
th_actual = th0
pth_actual = pth0
pr_actual = pr0

def w(r,th,pr,pth):
    return -m*g*(l0+r) * np.sin(th)

def H(r,th,pr,pth):
    return pth/(m*pow(2,l0+r))

def G(r,th,pr,pth):
    return pth/(m*pow(3,l0+r)) + m*g*r*np.cos(th) - k*r

def f(r,th,pr,pth):
    return pr/m

def RK4(func,r,th,pr,pth):
    k1 = func(r,th,pr,pth)
    k2 = func(r + h/2 * k1, th + h/2 * k1,pr + h/2 * k1, pth + h/2 * k1)
    k3 = func(r + h/2 * k2, th + h/2 * k2,pr + h/2 * k2, pth + h/2 * k2)
    k4 = func(r + h* k3, th + h * k3, pr + h * k3, pth + h * k3)
    return h/6 * (k1 + 2*k2 + 2*k3 + k4)

r_list=[r_actual]
th_list=[th_actual]
pr_list=[pr_actual]
pth_list=[pth_actual]
t_list=[0]
x_list=[(l0 + r0) * np.sin(th0)]
y_list=[(-(l0+ r0) * np.cos(th0))]

for t in grillat:
    
    pth_sig = pth_actual + RK4(w,r_actual,th_actual,pr_actual,pth_actual)
    th_sig = th_actual + RK4(H,r_actual,th_actual,pr_actual,pth_actual)
    pr_sig = pr_actual + RK4(G,r_actual,th_actual,pr_actual,pth_actual)
    r_sig = r_actual + RK4(f,r_actual,th_actual,pr_actual,pth_actual)

    pth_actual = pth_sig
    th_actual = th_sig
    pr_actual = pr_sig
    r_actual = r_sig

    pth_list.append(pth_actual)
    th_list.append(th_actual)
    pr_list.append(pr_actual)
    r_list.append(r_actual)
    t_list.append(t)
    x_list.append((l0 + r_actual) * np.sin(th_actual))
    y_list.append(-(l0+ r_actual) * np.cos(th_actual))

fig, ax = plt.subplots()
ax.set_xlabel("r")
ax.set_ylabel('Pr')
grafico, = ax.plot(r_list,pr_list,label = 'Espacio de Fases estiramiento')

fig2, ax2 = plt.subplots()
ax2.set_xlabel("th")
ax2.set_ylabel("Pth")
grafico2, = ax2.plot(th_list,pth_list,label = 'Espacio de Fases angulo')

fig3, ax3 = plt.subplots()
ax3.set_xlabel("t")
ax3.set_ylabel("th")
grafico3, =ax3.plot(t_list,th_list,label="th en funcion de t")


fig4, ax4 = plt.subplots()
ax4.set_xlabel("x")
ax4.set_ylabel("y")
grafico4, =ax4.plot(x_list,y_list,label="Posicion") 


ax.legend()
ax2.legend()
ax3.legend()
ax4.legend()
plt.show()