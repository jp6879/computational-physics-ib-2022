import numpy as np
import matplotlib.pyplot as plt

#Numero de iteraciones
N = 200
#Inicializacion de los parametros r y las condiciones iniciales utilizadas
n_list = np.arange(1,N+1)
r_list = [1.5 , 2.9 , 3.3 , 3.5 , 3.55 , 3.59 , 3.83 , 4]
x0_list = [0.1, 0.30, 0.42, 0.80]
#Loop para cada r
for r in r_list:
    #Loop para cada condicion inicial x0
    for x0 in x0_list:
        #inicializacion de la lista que contiene la sucesion del mapeo logistico
        x_list = [x0]
        #Loop de iteraciones hasta el tiempo n = N
        for n in n_list:
            #Ecuacion del mapeo logistico para x_n+1
            x_list.append(r * x_list[-1] * (1 - x_list[-1]))
        #Grafico de las trayectorias x_n en funcion de n para
        fig, ax = plt.subplots()
        ax.set_xlabel('n')
        ax.set_ylabel('x_n')
        ax.scatter(n_list[int(N/3):N],x_list[int(N/3):N],s = 10,c = 'blue',label = f'Para condicion inicial {x0} y r = {r}')
        x_list = [x0]
        ax.legend()
        plt.show()

N2 = 1000000
n_list = np.arange(1000,N2)

r_caos = 4
for x0 in x0_list:
    x_list = [x0]
    for n in n_list:
        x_list.append(r_caos * x_list[-1] * (1 - x_list[-1]))
    fig,ax2 = plt.subplots()
    ax2.set_xlabel('x_n')
    ax2.set_ylabel('Cantidad')
    ax2.hist(x_list,label = f'Histograma para r = {r} y condicion inicial {x0}')
    ax2.legend()
    plt.show()

