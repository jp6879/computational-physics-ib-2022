import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
T = 500
N = 500

x = np.zeros(N)
t = np.array([[0]*N]*T)

for j in range(N):
    x[j] = np.random.randint(0,2)
    if(x[j] == 1):
        x[j] = 255
t[0] = x

for i in range(1,T):
    for j in range(1,N-1):
        if(
        ((x[j-1] == 0 and x[j] == 0)
        or (x[j-1] == 0 and x[j] == 0)
        or (x[j] == 0 and x[j+1] == 0)) or (x[j-1] == 255 and x[j] ==255)):
            x[j] = 0
        else:
            x[j] = 255
    t[i] = x

data = np.concatenate(t)
im  = Image.new("L",(N,T))
im.putdata(data)
im.save("3_b.png")