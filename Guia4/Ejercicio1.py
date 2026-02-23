import numpy as np
import math
import random
import matplotlib.pyplot as plt


N = 10000
sigma = 0.7
xmed = 0

def gaussiana(x):
    return np.exp(-(x - xmed)**2 / (2 * sigma**2))/(np.sqrt(2*math.pi) * sigma)

pmax = gaussiana(xmed)

histograma = np.array([])

for _ in range(N):
    x_rand = (xmed-4*sigma) + random.random()*(8*sigma)
    w = random.random()*pmax
    if(gaussiana(x_rand) > w):
        histograma = np.append(histograma,x_rand)

fig, ax = plt.subplots()
ax.hist(histograma,histtype='bar', density=True)
plt.show()
