import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

L = 1024

file = open(r"C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia5/Datos_Grilla_Crudos.txt", "r")
file2 = open(r"C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia5/Datos_Caminantes.txt", "r")

tiempos = np.array([])
tiempos = np.loadtxt(file2,delimiter=',')

red = np.array([])
red = np.loadtxt(file, delimiter=',')

red_verdadera = np.zeros((L, L))

tiempos = np.sort(tiempos)


for i in range(L):
    for j in range(L):
        if(red[i*L+j] != 0):
            red_verdadera[i, j] = red[i*L+j]
        else:
            red_verdadera[i,j] = -1

fig, ax = plt.subplots()
cmap=plt.cm.spring
cmap.set_under('black')
cmap.set_over('orange')
ax.matshow(red_verdadera, cmap=cmap,vmin=0,vmax = tiempos[int(len(tiempos)/2)])

#norm = mpl.colors.Normalize(vmin = 6e2, vmax = 8e5)
#ax[1] = plt.plot()
#fig.colorbar(mpl.cm.ScalarMappable(norm=norm,cmap=cmap),
#            cax=ax[0], orientation='vertical')

plt.show()