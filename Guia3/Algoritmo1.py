import numpy as np 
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