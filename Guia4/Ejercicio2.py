import numpy as np
import matplotlib.pyplot as plt
import random

R = 1
L = R*2
N = 1000000

N_in = 0

for _ in range(N):
    Random_P = (random.uniform(-1,1),random.uniform(-1,1) )
    if(np.sqrt(Random_P[0]**2 + Random_P[1]**2) <= R):
        N_in+=1
Area_Rectangulo = L*L
Circle_Area = (N_in/N)*(Area_Rectangulo)

Aprox_Pi = (Circle_Area)/(R*R)
Error_Area_Circulo = np.sqrt(Circle_Area * (Area_Rectangulo - Circle_Area)) / np.sqrt(N)
Error_en_Pi = (Error_Area_Circulo/Circle_Area) * Aprox_Pi

print(f'El area del circulo es : {Circle_Area} +- {Error_Area_Circulo}')
print(f'El valor de Pi aproximado con el circulo es: {Aprox_Pi} +- {Error_en_Pi}')

N_2 = N
N3D_in = 0

for _ in range(N_2):
    Random_3DP = (random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1))
    if(np.sqrt(Random_3DP[0]**2 + Random_3DP[1]**2 + Random_3DP[2]**2) <= R):
        N3D_in +=1

Volumen_Cubo = L*L*L
Volumen_Esfera = (N3D_in/N_2) * Volumen_Cubo

Aprox_Pi_2 = (3 * Volumen_Esfera) / (4 * R*R*R)
Error_Volumen_Esfera = np.sqrt(Volumen_Esfera*(Volumen_Cubo - Volumen_Esfera) / N_2)
Error_en_Pi_2 = (Error_Volumen_Esfera/Volumen_Esfera) * Aprox_Pi_2
print(f'El volumen de la esfera es: {Volumen_Esfera} +- {Error_Volumen_Esfera}')
print(f'El valor de Pi aproximado es con la esfera es: {Aprox_Pi_2} +- {Error_en_Pi_2}')