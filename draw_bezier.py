import Bezier
import matplotlib.pyplot as plt
import numpy as np
import random
import time

arr = []
def gen_control_pts(n):
    global arr
    arr = []
    for _ in range(n):
        arr.append([random.uniform(-10, 10), random.uniform(-10, 10)])

def draw_curve():
    plt.clf()
    t_points = np.arange(0, 1, 0.01)
    points = np.array(arr)
    curve = Bezier.Bezier.Curve(t_points, points)
    plt.plot(curve[:, 0], curve[:, 1])

def graphics():
    plt.xlim(-10, 10)
    plt.ylim(-10, 10)
    ax = plt.gca()
    ax.xaxis.set_visible(False)
    ax.yaxis.set_visible(False)
    plt.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set_facecolor("black")
    plt.draw()


RATE_LIMIT = .01 #100 dots per second
def onhover(event):
    if event.inaxes and event.button == 1:
        now = time.time()
        last_hover_time = getattr(onhover, 'last_hover_time', None)
        if last_hover_time is not None and (now - last_hover_time) < RATE_LIMIT:
            return
        onhover.last_hover_time = now

        ax = plt.gca()
        ax.scatter(event.xdata, event.ydata, color='white')
        plt.draw()

def onrelease(event):
    if event.inaxes and event.button == 1:
        gen_control_pts(random.randint(3, 8))
        draw_curve()
        graphics()

plt.connect('button_release_event', onrelease)
plt.connect('motion_notify_event', onhover)

gen_control_pts(3)
draw_curve()
graphics()
ax = plt.gca()
plt.show()
