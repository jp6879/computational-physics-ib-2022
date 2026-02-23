import numpy as np
import matplotlib.pyplot as plt

#Numero de iteraciones
N = 200
#Valores de r y condiciones iniciales
r_list = [1.5 , 2.9 , 3.3 , 3.5 , 3.55 , 3.59 , 3.83 , 4]
x0_list = [0.2, 0.35, 0.65, 0.80]
#Numero de iteraciones descartadas
Ndrop = 100
#Inicialicion de la lista que contiene los valores de la trayectoria
x = np.zeros(N)

#Loop para r
for r in r_list:
    #Loop para las condiciones iniciales
    for x0 in x0_list:
        x[0] = x0
        for n in range(N-1):
            #Ecuacion del mapeo logistico
            x[n+1] = r * x[n] * (1 - x[n])

        fig, trayax = plt.subplots()
        trayax.set_xlabel('n')
        trayax.set_ylabel('$x_n$')
        trayax.scatter(np.arange(Ndrop,N),x[Ndrop:], s = 10, c = 'blue',label = f'Para condicion inicial $x_0$ = {x0} y $r$ = {r}')
        trayax.legend()
        plt.show()

N2 = 1000000
N2drop = 1000
r_caos = [3.59 , 3.83 , 4]
x0 = 0.43
x = np.zeros(N2)
for r in r_caos:
    x[0] = x0
    for n in range(N2-1):
        x[n+1] = r * x[n] * (1 - x[n])

    fig, histo = plt.subplots()
    histo.set_xlabel('$x_n$')
    histo.set_ylabel('Repeticiones')
    histo.hist(x[N2drop:],label = f'Histograma para $r$ = {r} y condicion inicial $x_0 = {x0}$', color = 'purple')
    histo.legend()
    plt.show()