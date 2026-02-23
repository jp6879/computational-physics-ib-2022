from __future__ import print_function
from cProfile import label
import string
from tkinter.tix import ListNoteBook
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import itertools

def LJ(r):
    return (4* ((1/r)**12 - (1/r)**6))

x = np.linspace(0.95,3,500)

plt.plot(x,LJ(x))
plt.grid("ON")
plt.xlabel('$r/\sigma}$')
plt.ylabel('$U/\epsilon}$')
plt.legend()
plt.show()