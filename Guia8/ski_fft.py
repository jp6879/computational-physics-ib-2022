import numpy as np
import matplotlib.pyplot as plt
from skimage.io import imread, imshow
from skimage.color import rgb2hsv, rgb2gray, rgb2yuv
from skimage import color, exposure, transform
from skimage.exposure import equalize_hist
from PIL import Image
dir = dir = 'C:/Users/ibadmin/Desktop/ib/FISCOM/Guias/Guia8'
"""
img = Image.open(dir + '/torax.png')
img.convert('L')
img.save('torax_gray.png')
"""

img_gray = imread(dir + '/torax_gray.png')

fft_img_gray = np.fft.fftshift(np.fft.fft2(img_gray))
plt.imshow(np.log(abs(fft_img_gray)), cmap='gray')
plt.show()

