import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import random

expectedDot = [0,0]

def draw_bounds():
    pointA = (random.uniform(-10, 10), random.uniform(-10, 10))
    pointB = (random.uniform(-10, 10), random.uniform(-10, 10))
    hsv_color = (random.uniform(0, 1), 1, 1)
    rgb_color = mcolors.hsv_to_rgb(hsv_color)
    plt.scatter(*pointA, color=rgb_color)
    plt.scatter(*pointB, color=rgb_color)
    global expectedDot
    expectedDot[0] = (pointA[0]+pointB[0])/2
    expectedDot[1] = (pointA[1]+pointB[1])/2

def draw_midpoint():
    plt.scatter(*expectedDot, color='white')

def graphics():
    plt.xlim(-10, 10)
    plt.ylim(-10, 10)
    ax = plt.gca()
    ax.set_facecolor("black")
    ax.xaxis.set_visible(False)
    ax.yaxis.set_visible(False)
    plt.subplots_adjust(left=0, right=1, bottom=0, top=1)
    plt.draw()

def onrelease(event):
    plt.clf()
    draw_bounds()
    graphics()

def onpress(event):
    draw_midpoint()
    graphics()

draw_bounds()
plt.connect('button_release_event', onrelease)
plt.connect('button_press_event', onpress)
graphics()
plt.show()
