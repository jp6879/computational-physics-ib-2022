from cmath import log
import numpy as np
import matplotlib.pyplot as plt

N = 50
r = 3.65
dx = 0.0001

x01 = 0.5
x02 = x01 + dx

x1 = np.zeros(N)
x2 = np.zeros(N)
deltax = np.zeros(N)
x1[0] = x01
x2[0] = x02
for n in range(N-1):
    x1[n+1] = r * x1[n] * (1 - x1[n]) 
    x2[n+1] = r * x2[n] * (1 - x2[n])

for i in range(N):
    deltax[i] = abs(x1[i] - x2[i])

fig, ax = plt.subplots()
ax.set_xlabel('n')
ax.set_ylabel('$|\Delta x|$')
ax.set_yscale('log')
ax.scatter(range(N),deltax,color = 'black',s = 5, label = f'Diferencias absolutas entre condiciones iniciales $x_1 = {x01}$ y $x_2 = {x02}$')
plt.show()


