from cProfile import label
from sre_parse import parse_template
import numpy as np
import matplotlib.pyplot as plt

t0 = 0
tf = 31
n = 1000000
p0 = 1
x0 = 1

h = (tf - t0) / n

p_actual = p0
x_actual = x0

ps=[]
xs=[]

ps.append(p0)
xs.append(x0)


Energias=[]
grillat = np.arange(t0,tf,h)

for t in grillat:
    pt = p_actual + h*(-x_actual)
    xt = x_actual + h*p_actual
    Energias.append((p_actual*p_actual )/2 + (x_actual*x_actual)/2)
    p_actual = pt
    x_actual = xt
    ps.append(pt)
    xs.append(xt)

fig, ax = plt.subplots()
ax.set_xlabel("x")
ax.set_ylabel('P')
fig2, ax2 = plt.subplots()
ax2.set_xlabel("t")
ax2.set_ylabel("E")
grafico, = ax.plot(xs,ps,label = 'Espacio de Fases')
grafico2, = ax2.plot(grillat,Energias,label='Energia en funcion del tiempo')
ax.legend()
ax2.legend()
plt.show()