import numpy as np
import matplotlib.pyplot as plt

class Caminante():
    
    def __init__(self,x_0,N):
        self.N = N
        self.Caminata = np.zeros(N)
        self.Caminata[0] = x_0
    
    def iniciar(self):
        for n in range(1,self.N):
            self.Caminata[n] = self.Caminata[n-1] + np.random.choice([-1,1])

NEnsemble = 100
TiempoSim = 1000

fig, ax = plt.subplots()
ax.set_xlabel('Tiempo')
ax.set_ylabel('Posición')
ax.set_xlim(0,TiempoSim)
for _ in range(NEnsemble):
    Caminante_temp = Caminante(0,TiempoSim)
    Caminante_temp.iniciar()
    ax.plot(range(TiempoSim), Caminante_temp.Caminata, lw = 0.5)

plt.show()
