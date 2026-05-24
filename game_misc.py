import numpy as np
import matplotlib.colors as mcolors
from matplotlib import pyplot as plt
from matplotlib.backend_bases import MouseButton
import matplotlib.patches as patches
import random

DOT_BOUND = 100 # Target 300 | 100
LINE_BOUND = 50 # Target 150 | 50
CURVE_BOUND = 8 # Target 100 | 33

TRIP_BOUND = 3 # Target 150 | 50
QUAD_BOUND = 3 # Target 150 | 50
ELLIPSE_BOUND = 8 # Target 150 | 50

TIME_BASED = False
WAIT_TIME = 10 # seconds

first = True
expect = 0
def graphics():
    plt.xlim(-10, 10)
    plt.ylim(-10, 10)
    ax = plt.gca()
    ax.set_facecolor("black")
    ax.xaxis.set_visible(False)
    ax.yaxis.set_visible(False)
    plt.subplots_adjust(left=0, right=1, bottom=0, top=1)
    global first
    if first:
        plt.ion()
        ax.grid(True)
        plt.show()
        first = False
    else:
        plt.draw()

def gen_dots():
    plt.clf()
    global expect
    expect = (random.randint(50, DOT_BOUND)) # make easier by setting this to smaller

    points = []
    for _ in range(expect):
        point = (random.uniform(-10, 10), random.uniform(-10, 10))
        if point not in points:
            points.append(point)
        else:
            expect-=1
        plt.plot(point[0], point[1], 'b-')
        hsv_color = (random.uniform(0, 1), 1, 1)
        rgb_color = mcolors.hsv_to_rgb(hsv_color)
        plt.scatter(*point, color=rgb_color)

def gen_lines():
    plt.clf()
    global expect
    expect = (random.randint(8, LINE_BOUND)) # make easier by setting this to smaller

    for _ in range(expect):
        pointA = (random.uniform(-10, 10), random.uniform(-10, 10))
        pointB = (random.uniform(-10, 10), random.uniform(-10, 10))
        hsv_color = (random.uniform(0, 1), 1, 1)
        rgb_color = mcolors.hsv_to_rgb(hsv_color)
        plt.plot([pointB[0], pointA[0]], [pointB[1], pointA[1]], color=rgb_color)

import Bezier
def gen_curves():
    plt.clf()
    global expect
    expect = random.randint(3, CURVE_BOUND) # make easier by setting this to smaller

    for _ in range(expect):
        arr = []
        for _ in range(random.randint(3, 8)):
            arr.append([random.uniform(-10, 10), random.uniform(-10, 10)])
        t_points = np.arange(0, 1, 0.01)
        points = np.array(arr)
        curve = Bezier.Bezier.Curve(t_points, points)

        hsv_color = (random.uniform(0, 1), 1, 1)
        rgb_color = mcolors.hsv_to_rgb(hsv_color)
        plt.plot(curve[:, 0], curve[:, 1], color=rgb_color)

def gen_triangles():
    plt.clf()
    global expect
    expect = (random.randint(2, TRIP_BOUND)) # make easier by setting this to smaller

    for _ in range(expect):
        pointA = (random.uniform(-10, 10), random.uniform(-10, 10))
        pointB = (random.uniform(-10, 10), random.uniform(-10, 10))
        pointC = (random.uniform(-10, 10), random.uniform(-10, 10))
        hsv_color = (random.uniform(0, 1), 1, 1)
        rgb_color = mcolors.hsv_to_rgb(hsv_color)
        plt.plot([pointB[0], pointA[0]], [pointB[1], pointA[1]], color=rgb_color)
        plt.plot([pointC[0], pointA[0]], [pointC[1], pointA[1]], color=rgb_color)
        plt.plot([pointC[0], pointB[0]], [pointC[1], pointB[1]], color=rgb_color)

def gen_quads():
    plt.clf()
    global expect
    expect = random.randint(2, QUAD_BOUND) # make easier by setting this to smaller

    for _ in range(expect):
        Center = (random.uniform(-3, 3), random.uniform(-3, 3))
        alfa = random.uniform(0, np.pi)
        beta = np.pi - alfa
        theta = random.uniform(0, np.pi)
        dist = np.random.uniform(0, 10, 4)
        pointA = (Center[0] + dist[0]*np.cos(theta), Center[1] + dist[0]*np.sin(theta))
        pointB = (Center[0] + dist[1]*np.cos(theta-alfa), Center[1] + dist[1]*np.sin(theta-alfa))
        pointC = (Center[0] + dist[2]*np.cos(theta-alfa-beta), Center[1] + dist[2]*np.sin(theta-alfa-beta))
        pointD = (Center[0] + dist[3]*np.cos(theta+beta), Center[1] + dist[3]*np.sin(theta+beta))
        hsv_color = (random.uniform(0, 1), 1, 1)
        rgb_color = mcolors.hsv_to_rgb(hsv_color)
        plt.plot([pointB[0], pointA[0]], [pointB[1], pointA[1]], color=rgb_color)
        plt.plot([pointD[0], pointA[0]], [pointD[1], pointA[1]], color=rgb_color)
        plt.plot([pointC[0], pointB[0]], [pointC[1], pointB[1]], color=rgb_color)
        plt.plot([pointD[0], pointC[0]], [pointD[1], pointC[1]], color=rgb_color)
        plt.scatter(*Center, color=rgb_color)

def gen_ellipses():
    plt.clf()
    global expect
    expect = (random.randint(2, ELLIPSE_BOUND)) # make easier by setting this to smaller
    ax = plt.gca()

    for _ in range(expect):
        Center = (random.uniform(-10, 10), random.uniform(-10, 10))
        e = patches.Ellipse(Center,
                width=random.uniform(1, 10), height=random.uniform(0, 10),
                angle=random.uniform(0, 360))
        ax.add_artist(e)
        e.set_clip_box(ax.bbox)
        hsv_color = (random.uniform(0, 1), 1, 1)
        rgb_color = mcolors.hsv_to_rgb(hsv_color)
        e.set_facecolor('none')
        e.set_edgecolor(rgb_color)

def gen_percentage():
    plt.clf()
    global expect
    expect = 0
    percentage = random.randint(0, 100)

    for x in range(10): # make easier by setting this to smaller
        for y in range(10):
            point = (x*2-9, y*2-9)
            if random.randint(0, 100) > percentage:
                expect+=1
                plt.plot(point[0], point[1], 'b-')
                hsv_color = (random.uniform(0, 1), 1, 1)
                rgb_color = mcolors.hsv_to_rgb(hsv_color)
                plt.scatter(*point, s=10000, color=rgb_color)

terminate_flag = False
waiting = False
from inputimeout import inputimeout
def check_response(tolerance):
    global waiting, terminate_flag
    if not waiting:
        waiting = True
        print("Response:")
        while True:
            if TIME_BASED:
                try:
                    guess = inputimeout(timeout=WAIT_TIME)
                except Exception:
                    print("Timeout")
                    break
            else:
                try:
                    guess = input()
                except Exception:
                    print("Try again")
                    continue
            error = abs(float(guess) - expect)

            if error <= tolerance:
                break
            if terminate_flag:
                terminate_flag = False
                break

        waiting = False
        run_game(game)

def onpress(event):
    if event.button is MouseButton.MIDDLE:
        global TIME_BASED
        TIME_BASED = not TIME_BASED
        print("Time based", TIME_BASED)
    elif event.button is MouseButton.LEFT:
        global terminate_flag
        terminate_flag = True
        run_game(game)
    elif event.button is MouseButton.RIGHT:
        plt.text(-10, 9,  f"{expect:d}", dict(size=30), color='white')
        graphics()
    if event.key == 'q':
        terminate_flag = True
        game_select()

game = ''
def run_game(game):
    if game == "dot_count":
        gen_dots()
    elif game == "line_count":
        gen_lines()
    elif game == "curve_count":
        gen_curves()
    elif game == "trip_gen":
        gen_triangles()
    elif game == "quad_gen":
        gen_quads()
    elif game == "ell_gen":
        gen_ellipses()
    elif game == "percentage":
        gen_percentage()
    else:
        game_select()
        return
    graphics()
    check_response(0)

def game_select():
    print(
    "Number\n"
        "- dot_count: Count the number of dots\n"
        "- line_count: Count the number of lines\n"
        "- curve_count: Count the number of curves\n"
        "- percentage: Compute percentage occupied\n"
    'Generator\n'
        "- trip_gen: Count the number of triangle\n"
        "- quad_gen: Count the number of quads\n"
        "- ell_gen: Count the number of ellipses\n")
    global game
    game = input("Select game: ")
    run_game(game)


plt.connect('button_press_event', onpress)
game_select()
