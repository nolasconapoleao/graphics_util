import matplotlib.pyplot as plt
import numpy as np

density = 12
width = 3.8
heigth = 2.0
l = width / density

def graphics():
    plt.xlim(-width, width)
    plt.ylim(-heigth, heigth)
    ax = plt.gca()
    ax.xaxis.set_visible(False)
    ax.yaxis.set_visible(False)
    plt.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set_facecolor("black")
    plt.draw()

def make_grid():
    for j in range(-2*density, 2*density):
        for k in range(-density, density):
            quad_point = (j*l, k*l)
            plt.scatter(*quad_point, s=10, color='red')
            tri_point = (j*l + ((k%2)*l/2), k*l*np.sqrt(3)/2)
            plt.scatter(*tri_point, s=5, color='blue')

make_grid()
graphics()
plt.show()
