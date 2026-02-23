import numpy as np
import matplotlib.pyplot as plt

a = 1
b = 1
t0 = 0
tf = 10
x0 = 1.5
y0 = 1.5
hs = [0.1 , 0.2, 0.5, 1]

def F(x,y):
    return a - (b+1)*x + x*x*y

def G(x,y):
    return b*x - x*x*y

for h in hs:

    grilla = np.arange(t0,tf,h)

    def RK4(fprim,fsec,x,y):
        k1 = fprim(x,y)
        l1 = fsec(x,y)
        k2 = fprim(x + (h/2)*k1, y + (h/2)*l1)
        l2 = fsec(x + (h/2)*k1, y + (h/2)*l1)
        k3 = fprim(x + (h/2)*k2, y + (h/2)*l2)
        l3 = fsec(x + (h/2)*k2, y + (h/2)*l2)
        k4 = fprim(x + h*k3, y + h*l3)
        l4 = fsec(x + h*k3, y + h*l3)
        return h/6 * (k1 + 2*k2 + 2*k3 + k4)
    x_actual = x0
    y_actual = y0

    x_list = [x0]
    y_list = [y0]

    for t in grilla:
        x_sig = x_actual + RK4(F,G,x_actual,y_actual)
        y_sig = y_actual + RK4(G,F,y_actual,x_actual)

        x_actual = x_sig
        y_actual = y_sig

        x_list.append(x_actual)
        y_list.append(y_actual)

    fig, ax = plt.subplots()
    ax.set_xlabel("x")
    ax.set_ylabel('y')
    grafico, = ax.plot(x_list,y_list,label="Espacio de fases (x,y)")
    ax.legend()
    ax.plot()
    plt.show()
