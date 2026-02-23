from distutils.log import Log
from tkinter.font import NORMAL
import scipy 
from scipy.fft import ifftn
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.image as image
from matplotlib.colors import LogNorm
import numpy as np
from PIL import Image

dir = 'C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia8'
img = Image.open(dir + '/torax.png')
#image.imread(dir + '/torax.png')
img_gray = img.convert('L')


plt.imshow(img_gray)
Z = ifftn(img_gray)
plt.imshow(np.abs(Z),norm = LogNorm(vmin=min(img_gray)))
plt.show()

N = 30
f, ((ax1, ax2, ax3), (ax4, ax5, ax6)) = plt.subplots(
    2, 3, sharex='col', sharey='row')
xf = np.zeros((N, N))
xf[0, 5] = 1
xf[0, N-5] = 1
Z = ifftn(xf)
ax1.imshow(xf, cmap=cm.Reds)
ax4.imshow(np.real(Z), cmap=cm.gray)
xf = np.zeros((N, N))
xf[5, 0] = 1
xf[N-5, 0] = 1
Z = ifftn(xf)
ax2.imshow(xf, cmap=cm.Reds)
ax5.imshow(np.real(Z), cmap=cm.gray)
xf = np.zeros((N, N))
xf[5, 10] = 1
xf[N-5, N-10] = 1
Z = ifftn(xf)
ax3.imshow(xf, cmap=cm.Reds)
ax6.imshow(np.real(Z), cmap=cm.gray)
plt.show()
