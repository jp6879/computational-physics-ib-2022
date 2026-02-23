import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

N = 120

def paso(frames,img,red,N):
    red_actualizada = red.copy()

    for i in range(N):
        for j in range(N):
            total_on = 0
            total_off = 0
            if(red[i,(j-1)%N] == 0):
                total_off += 1
            else:
                total_on += 1
            
            if(red[i,(j+1)%N] == 0):
                total_off += 1
            else:
                total_on += 1
            
            if(red[(i-1)%N,j] == 0):
                total_off += 1
            else:
                total_on +=1

            if(red[(i+1)%N,j] == 0):
                total_off += 1
            else:
                total_on +=1

            if(red[(i-1)%N,(j-1)%N] == 0):
                total_off += 1
            else:
                total_on +=1

            if(red[(i+1)%N,(j-1)%N] == 0):
                total_off += 1
            else:
                total_on +=1

            if(red[(i-1)%N,(j+1)%N] == 0):
                total_off += 1
            else:
                total_on +=1

            if(red[(i+1)%N,(j+1)%N] == 0):
                total_off += 1
            else:
                total_on +=1



            if(red[i,j] == 255):
                if((total_on < 2) or (total_on > 3)):
                    red_actualizada[i,j] = 0

            else:
                if(total_on == 3):
                    red_actualizada[i,j] = 255
                    
    img.set_data(red_actualizada)
    red[:] = red_actualizada[:]
    return img,

def randomGrid(N):
	return np.random.choice([0,255], N*N, p=[0.8, 0.2]).reshape(N, N)

red = np.array([])
red = randomGrid(N)


fig, ax = plt.subplots()
ax.axis('off')
img = ax.imshow(red,cmap = 'inferno', interpolation='bilinear')
ani = animation.FuncAnimation(fig, paso, fargs=(img, red, N, ),
                            interval=60,
                            save_count=50)
plt.show()
