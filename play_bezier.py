import numpy as np
import random
import Bezier
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.backend_bases import MouseButton

ctrl_pts = []
bezier_order = 1 # 1 means 3
guide = True
rotate = 0
distance = 8
open = False

def gen_control_pts():
    global ctrl_pts
    ctrl_pts = []
    ctrl_pts.append([distance*np.cos(rotate), distance*np.sin(rotate)])
    for _ in range(bezier_order):
        ctrl_pts.append([random.uniform(-10, 10), random.uniform(-10, 10)])
    ctrl_pts.append([distance*np.cos(rotate+np.pi), distance*np.sin(rotate+np.pi)])
    if not open:
        ctrl_pts.append(ctrl_pts[0])

def rotate_ctrl(diff):
    global ctrl_pts
    rotated_pts = []
    for point in ctrl_pts:
        distance = np.sqrt(np.pow(point[0],2) + np.pow(point[1],2))
        angle = np.atan2(point[1], point[0])

        rotated_angle = angle + diff
        rotated_pts.append([distance*np.cos(rotated_angle), distance*np.sin(rotated_angle)])
    ctrl_pts.clear()
    ctrl_pts = rotated_pts

def mirror_ctrl():
    global ctrl_pts
    mirror_pts = []
    for point in ctrl_pts:
        distance = np.sqrt(np.pow(point[0],2) + np.pow(point[1],2))
        angle = np.atan2(point[1], point[0])

        mirror_angle = 2*rotate - angle
        mirror_pts.append([distance*np.cos(mirror_angle), distance*np.sin(mirror_angle)])
    ctrl_pts.clear()
    ctrl_pts = mirror_pts

def draw_curve():
    t_points = np.arange(0, 1, 0.01)
    points = np.array(ctrl_pts)
    curve = Bezier.Bezier.Curve(t_points, points)
    hsv_color = (random.uniform(0, 1), 1, 1)
    rgb_color = mcolors.hsv_to_rgb(hsv_color)
    plt.plot(curve[:, 0], curve[:, 1], color=rgb_color)
    plt.plot([ctrl_pts[0][0], ctrl_pts[-1][0]], [ctrl_pts[0][1], ctrl_pts[-1][1]], linestyle='dotted')

def draw_controls():
    points = np.array(ctrl_pts)
    plt.plot(points[:, 0], points[:, 1], linestyle='dotted')

def graphics():
    plt.xlim(-10, 10)
    plt.ylim(-10, 10)
    ax = plt.gca()
    ax.set_facecolor("black")
    ax.xaxis.set_visible(False)
    ax.yaxis.set_visible(False)
    plt.subplots_adjust(left=0, right=1, bottom=0, top=1)
    plt.draw()

def reset_canvas():
    plt.clf()
    draw_curve()
    if guide:
        draw_controls()
    graphics()

def onrelease(event):
    reset_canvas()

def onpress(event):
    global ctrl_pts
    global open
    if event.button is MouseButton.MIDDLE:
        gen_control_pts()
    elif event.button is MouseButton.LEFT:
        mirror_ctrl()
    elif event.button is MouseButton.RIGHT:
        open = not open
        if open:
            ctrl_pts.pop()
        else:
            ctrl_pts.append(ctrl_pts[0])
    reset_canvas()

def onscroll(event):
    global rotate
    if event.button == 'up':
        rotate += np.pi / 18
        rotate_ctrl(np.pi / 18)
    elif event.button == 'down':
        rotate -= np.pi / 18
        rotate_ctrl(-np.pi / 18)
    reset_canvas()

def key_press(event):
    global bezier_order
    if event.key == "up":
        bezier_order += 1
    if event.key == 'down':
        bezier_order -= 1
    if event.key == " ":
        gen_control_pts()
    if event.key == "g":
        global guide
        guide = not guide
    reset_canvas()

gen_control_pts()
plt.connect('button_release_event', onrelease)
plt.connect('button_press_event', onpress)
plt.connect('scroll_event', onscroll)
plt.connect('key_press_event', key_press)
draw_curve()
graphics()
plt.show()
