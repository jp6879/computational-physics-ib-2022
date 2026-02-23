import numpy as np
import matplotlib as plt
#Grilla para el grafico de las funciones
x = np.linspace(0,1.2,100)
#Inicializacion de r y condicion inicial
r_list = [4]
x0_list = [0.3]

#Numero de iteraciones
N = 500
n_list = np.arange(N)

#Funcion identidad
y1 = x

#Funcion del mapeo logistico
def comp (x):
    return r*(1 - x)*x

for r in r_list:
    y2 = comp(y1) #f
    y3 = comp(y2) #f2
    y4 = comp(y3) #f3
    y5 = comp(y4) #f4
    y6 = comp(y5) #f5
    y7 = comp(y6) #f6
    y8 = comp(y7) #f7
    y9 = comp(y8) #f8

    for x0 in x0_list:
        x_list = [x0]
        #Calculo de la trayectoria
        for n in n_list:
            x_list.append(r * x_list[-1] * (1 - x_list[-1]))
        
        fig, ax = plt.subplots()
        ax.set_xlabel('$x_n$')
        ax.set_ylabel('$x_{n+1}$')
        #Grafico del diagrama cobweb
        ax.plot([x_list[0],x_list[0]],[0,x_list[1]],linewidth=1,color='red')
        for i in range(len(x_list)-2):
            p1 = [x_list[i],x_list[i+1]]
            p2 = [x_list[i+1],x_list[i+1]]
            p3 = [x_list[i+1],x_list[i+2]]
            ax.plot(p1,p2,linewidth=1,color = 'red')
            ax.plot(p2,p3,linewidth=1,color = 'red')
            
        ax.plot(x, y1, linewidth = 2.0, color = 'black')
        ax.plot(x, y9, linewidth = 2.0, color = 'blue',label = '$f^8$')
        ax.plot(x, y2, linewidth = 2.0, color = 'green', label = f'Cobweb para condicion inicial $x_0$ = {x0} y $r$ = {r}')