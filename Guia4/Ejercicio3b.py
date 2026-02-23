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


NEnsemble = 100000
TiempoSim = 10000

fig, ax = plt.subplots()

Histo_tiempo = np.array([])

for _ in range(NEnsemble):
    Caminante_temp = Caminante(0,TiempoSim)
    Caminante_temp.iniciar()
    Histo_tiempo = np.append(Histo_tiempo, Caminante_temp.Caminata[int(TiempoSim/2)], axis=None)

ax.hist(Histo_tiempo,histtype='bar', density=True)

plt.show()
