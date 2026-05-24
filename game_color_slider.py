import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from matplotlib.backend_bases import MouseButton
import matplotlib.colors as mcolors
import random

def hue_submit(expression):
    hue_slider.set_val(float(expression))

def sat_submit(expression):
    sat_slider.set_val(float(expression))

def val_submit(expression):
    val_slider.set_val(float(expression))

def gen_color():
    global hsv_color_target
    global color_target
    hsv_color_target = (random.uniform(0, 1), random.uniform(0, 1), random.uniform(0, 1))
    color_target = mcolors.hsv_to_rgb(hsv_color_target)

def update(val):
    ax.set_facecolor(color_target)

    hsv_color = (hue_slider.val / 360.0, sat_slider.val/100, val_slider.val/100)
    rgb_color = mcolors.hsv_to_rgb(hsv_color)
    point = (0, 0)
    ax.scatter(*point, s=100000, color=rgb_color)
    plt.draw()

def onpress(event):
    if event.button is MouseButton.RIGHT:
        hue_slider.set_val(hsv_color_target[0]*360)
        sat_slider.set_val(hsv_color_target[1]*100)
        val_slider.set_val(hsv_color_target[2]*100)
    elif event.button is MouseButton.MIDDLE:
        gen_color()
        update(0)


fig, ax = plt.subplots()
fig.subplots_adjust(left=.4, bottom=0.25)
plt.xlim(-8, 2)
plt.ylim(-10, 10)

WIDTH, HEIGHT, TOP = .3, .8, .1
axhue = fig.add_axes([0.0, TOP, WIDTH, HEIGHT])
axsat = fig.add_axes([0.2, TOP, WIDTH, HEIGHT])
axval = fig.add_axes([0.4, TOP, WIDTH, HEIGHT])
hue_slider = Slider( ax=axhue, label='Hue',        valmin=0, valmax=360, valinit=0,   valfmt='%d', valstep=1, orientation='vertical')
sat_slider = Slider( ax=axsat, label="Saturation", valmin=0, valmax=100, valinit=100, valfmt='%d', valstep=1, orientation='vertical')
val_slider = Slider( ax=axval, label="Value",      valmin=0, valmax=100, valinit=100, valfmt='%d', valstep=1, orientation='vertical')

hsv_color_target = (random.uniform(0, 1), random.uniform(0, 1), random.uniform(0, 1))
color_target = mcolors.hsv_to_rgb(hsv_color_target)

hue_slider.on_changed(update)
sat_slider.on_changed(update)
val_slider.on_changed(update)
ax.set_facecolor("black")
ax.xaxis.set_visible(False)
ax.yaxis.set_visible(False)
plt.subplots_adjust(left=0, right=1, bottom=0, top=1)

plt.connect('button_press_event', onpress)
gen_color()
update(0)
plt.show()
