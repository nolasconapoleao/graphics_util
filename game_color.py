import random
from matplotlib import pyplot as plt
from matplotlib.backend_bases import MouseButton, MouseEvent
import matplotlib.patches as patches
import matplotlib.colors as mcolors
import numpy as np

hint  = False
first  = True
hue, sat, val  = 0, 0, 0
rgb_color = []

def graphics():
    global first
    plt.xlim(-10, 10)
    plt.ylim(-10, 10)
    ax = plt.gca()
    ax.set_facecolor("black")
    ax.xaxis.set_visible(False)
    ax.yaxis.set_visible(False)
    plt.subplots_adjust(left=0, right=1, bottom=0, top=1)
    if first:
        plt.ion()
        ax.grid(True)
        plt.show()
        first = False
    else:
        plt.draw()

def overlay_hint():
    global hue, sat, val
    INDICATOR_SIZE = 1000
    H_DIVS, S_DIV, V_DIV = 180, 40, 40

    OUTTER_RADIUS, INNER_RADIUS = 8, 7.3
    for k in range(H_DIVS):
        indicator = (OUTTER_RADIUS*np.cos(2*k/H_DIVS*np.pi), OUTTER_RADIUS*np.sin(2*k/H_DIVS*np.pi))
        plt.scatter(*indicator, s=INDICATOR_SIZE, color=mcolors.hsv_to_rgb((k/H_DIVS, sat, val)))

        # Markers
        indicator = (INNER_RADIUS*np.cos(2*k/H_DIVS*np.pi), INNER_RADIUS*np.sin(2*k/H_DIVS*np.pi))
        if k % 90 == 0:
            plt.scatter(*indicator, color='blue') 
        elif k % 30 == 0:
            plt.scatter(*indicator, color='green')
        elif k % 10 == 0:
            plt.scatter(*indicator, color='red')

    UPPER_BOUND, LOWER_BOUND = -9.5, -8.5
    for k in range(S_DIV):
        indicator = (20*k/S_DIV-10, UPPER_BOUND)
        plt.scatter(*indicator, s=INDICATOR_SIZE, color=mcolors.hsv_to_rgb((hue, k/S_DIV, val)))
        
        # Markers
        indicator = (20*k/S_DIV-10, LOWER_BOUND)
        if k == 50:
            plt.scatter(*indicator, color='blue')
        elif k % 10 == 0 and k != 0:
            plt.scatter(*indicator, color='red')

    UPPER_BOUND, LOWER_BOUND = -9.5, -8.5
    for k in range(V_DIV):
        indicator = (UPPER_BOUND, 20*k/V_DIV-10)
        plt.scatter(*indicator, s=INDICATOR_SIZE, color=mcolors.hsv_to_rgb(((hue, sat, k/V_DIV))))

        # Markers
        indicator = (LOWER_BOUND, 20*k/V_DIV-10)
        if k == 50:
            plt.scatter(*indicator, color='blue')
        elif k % 10 == 0 and k != 0:
            plt.scatter(*indicator, color='red')

def gen_color(event):
    plt.clf()

    if event.button is MouseButton.LEFT:
        global hue, sat, val
        hue = random.uniform(0, 1)
        sat = random.uniform(0, 1)
        val = random.uniform(0, 1)
        hsv_color = (hue, sat, val)
        global rgb_color
        rgb_color = mcolors.hsv_to_rgb(hsv_color)

    rect = patches.Rectangle((-10, -10), 20, 20, color=rgb_color)
    ax = plt.gca()
    ax.add_patch(rect)

    if hint:
        overlay_hint()
    graphics()

def onpress(event):
    graphics()

    if event.button is MouseButton.LEFT:
        rect = patches.Rectangle((-2, 0), 4, 1, color='black')
        ax = plt.gca()
        ax.add_patch(rect)
        plt.text(-1.5, 0,  f"h{hue*360:.0f}º s{sat*100:.0f} v{val*100:.0f}", dict(size=30), color='white')

        # Show solution
        h = (8*np.cos(hue*2*np.pi), 8*np.sin(hue*2*np.pi))
        s = (20*sat-10, -9.5)
        v = (-9.5, 20*val-10)

        plt.scatter(*h, s=10000, color='black')
        plt.scatter(*h, s=5000, color=mcolors.hsv_to_rgb((hue, 1, 1)))
        plt.scatter(*s, s=10000, color='black')
        plt.scatter(*s, s=5000, color=mcolors.hsv_to_rgb((hue, sat, 1)))
        plt.scatter(*v, s=10000, color='black')
        plt.scatter(*v, s=5000, color=mcolors.hsv_to_rgb((hue, 0, val)))

    if event.button is MouseButton.RIGHT:
        global hint
        hint = not hint

plt.connect('button_press_event', onpress)
plt.connect('button_release_event', gen_color)
while True:
    e = MouseEvent
    e.button = MouseButton.LEFT
    gen_color(e)
    wait = input('Wait here')
