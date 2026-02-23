import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


file = open(r"C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia5/Datos_Grilla.txt","r")
red = np.array([])
while 1:
     
    #Lee caracter por caracter
    char = file.read(1)

    if(char == '2'):
        red = np.append(red,255)
        continue
    
    if((char != '5') and not(not char) and (char != '\n')):
        red = np.append(red,int(char))

    if not char:
        break

red_verdadera = np.zeros((1024,1024))

for i in range(1024):
    for j in range(1024):
        red_verdadera[i,j] = red[i*1024 + j]

fig, ax = plt.subplots()
ax.axis('off')
img = ax.imshow(red_verdadera,cmap = 'inferno', interpolation='bilinear')
plt.show()