from matplotlib import pyplot as plt
from matplotlib.backend_bases import MouseButton

first = True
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

A = [-8, 0]
C = [8, 0]
def make_frame():
    A2 = [-8, 8]
    C2 = [8, 8]
    O = [0, 0]
    O2 = [0, 8]
    plt.scatter(*A, color='white')
    plt.scatter(*C, color='white')
    plt.scatter(*O, color='white')

    plt.plot([C[0], A[0]], [C[1], A[1]], color='white', linestyle=(0,(5,10)))
    plt.plot([C[0], C2[0]], [C[1], C2[1]], color='white', linestyle=(0,(5,10)))

    plt.plot([A[0], A2[0]], [A[1], A2[1]], color='white', linestyle=(0,(5,10)))
    plt.plot([C2[0], A2[0]], [C2[1], A2[1]], color='white', linestyle=(0,(5,10)))

    plt.plot([O[0], O2[0]], [O[1], O2[1]], color='white', linestyle=(0,(5,10)))

    ax = plt.gca()
    circle = plt.Circle(O, 8, edgecolor='white', facecolor='none', linestyle=(0,(5,10)))
    ax.add_artist(circle)

def straight_line(A, B, _color):
    slope = np.tan(np.arctan2(B[1] - A[1], B[0] - A[0]))
    plt.axline(A, slope=slope, color=_color)

def dashed_line(A, B, _color):
    plt.plot([A[0], B[0]], [A[1], B[1]], color=_color, linestyle=(0,(5,10)))

def intersect(A, B, C, D):
    # https://en.wikipedia.org/wiki/Line%E2%80%93line_intersection#Given_two_points_on_each_line_segment
    num = (A[0]-C[0])*(C[1]-D[1]) - (A[1]-C[1])*(C[0]-D[0])
    den = ((A[0]-B[0])*(C[1]-D[1]) - (A[1]-B[1])*(C[0]-D[0]))
    if den == 0:
        den = .0001
    t =num / den
    return (A[0] + t*(B[0]-A[0]), A[1] + t*(B[1]-A[1]))

def circumcenter(A, B, C):
    # https://en.wikipedia.org/wiki/Circumcircle#Circumcenter_coordinates
    d = 2 * (A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1]) + C[0] * (A[1] - B[1]))
    if d == 0:
        return (0, 0), 0

    ux = ((A[0] * A[0] + A[1] * A[1]) * (B[1] - C[1]) + (B[0] * B[0] + B[1] * B[1]) * (C[1] - A[1]) + (C[0] * C[0] + C[1] * C[1]) * (A[1] - B[1])) / d
    uy = ((A[0] * A[0] + A[1] * A[1]) * (C[0] - B[0]) + (B[0] * B[0] + B[1] * B[1]) * (A[0] - C[0]) + (C[0] * C[0] + C[1] * C[1]) * (B[0] - A[0])) / d
    circumcenter = [ux, uy]

    dist = np.sqrt((circumcenter[0]-A[0])**2 + (circumcenter[1]-A[1])**2)
    return circumcenter, dist

def ellipse(P1, P2, P3, P4):
    HL1 = intersect(P1, P4, P2, P3)
    HL2 = intersect(P1, P3, P2, P4)
    angle = np.arctan2(HL2[0] - HL1[0], HL2[1] - HL1[1])

    C = [(P1[0]+P2[0]+P3[0]+P4[0])/4, (P1[1]+P2[1]+P3[1]+P4[1])/4]
    u1 = ((C[0]-P1[0])*np.sin(angle) + (C[1]-P1[1])*np.cos(angle))**2
    u2 = ((C[0]-P2[0])*np.sin(angle) + (C[1]-P2[1])*np.cos(angle))**2
    v1 = ((C[0]-P1[0])*np.cos(angle) + (C[1]-P1[1])*np.sin(angle))**2
    v2 = ((C[0]-P2[0])*np.cos(angle) + (C[1]-P2[1])*np.sin(angle))**2

    width = (u1*v2-u2*v1)/(u1-u2)
    height = (u2*v1-u1*v2)/(v1-v2)

    return abs(width), abs(height), angle

import numpy as np
P1 = [-8, -8]
P2 = [8, -8]
P3 = [8, -8]
P4 = [8, -8]
mode = True

def triangle():
    straight_line(P1, P2, 'red')
    straight_line(P1, P3, 'red')
    straight_line(P2, P3, 'red')

    MidA = [(P1[0]+P2[0])/2, (P1[1]+P2[1])/2]
    MidB = [(P1[0]+P3[0])/2, (P1[1]+P3[1])/2]
    MidC = [(P2[0]+P3[0])/2, (P2[1]+P3[1])/2]
    straight_line(MidA, P3, 'blue')
    straight_line(MidB, P2, 'blue')
    straight_line(MidC, P1, 'blue')

    Mid = [(P1[0]+P2[0]+P3[0])/3, (P1[1]+P2[1]+P3[1])/3]
    plt.scatter(*Mid, color='green')
    straight_line(MidA, Mid, 'green')
    straight_line(MidB, Mid, 'green')
    straight_line(MidC, Mid, 'green')

    circ, dist = circumcenter(P1, P2, P3)
    if dist == 0:
        graphics()
    plt.scatter(*circ, color='white')
    
    ax = plt.gca()
    circle = plt.Circle(circ, dist, edgecolor='white', facecolor='none')
    ax.add_artist(circle)
    graphics()

import matplotlib.patches as patches
def quadrilateral():
    straight_line(P1, P3, 'green')
    straight_line(P1, P4, 'green')
    straight_line(P2, P3, 'green')
    straight_line(P2, P4, 'green')

    dashed_line(P1, P2, 'blue')
    dashed_line(P3, P4, 'blue')

    Mid = intersect(P1, P2, P3, P4)
    GeoMid = [(P1[0]+P2[0]+P3[0]+P4[0])/4, (P1[1]+P2[1]+P3[1]+P4[1])/4]
    plt.scatter(*GeoMid, color='white')
    HL1 = intersect(P1, P4, P2, P3)
    HL2 = intersect(P1, P3, P2, P4)

    Mid1 = intersect(P1, P3, Mid, HL1)
    Mid2 = intersect(P2, P4, Mid, HL1)
    Mid3 = intersect(P1, P4, Mid, HL2)
    Mid4 = intersect(P2, P3, Mid, HL2)

    ax = plt.gca()
    width, height, angle = ellipse(P1, P2, P3, P4)
    print('width: {}, height: {}'.format(width, height))
    e = patches.Ellipse(GeoMid, width=width, height=height, angle=angle)
    e.set_facecolor('none')
    e.set_edgecolor('white')
    ax.add_artist(e)

    dashed_line(Mid1, Mid2, "red")
    dashed_line(Mid3, Mid4, "red")

    dashed_line(Mid1, Mid4, "yellow")
    dashed_line(Mid1, Mid3, "yellow")
    dashed_line(Mid2, Mid3, "yellow")
    dashed_line(Mid2, Mid4, "yellow")

    graphics()

def perspective():
    make_frame()

    P3 = intersect(P1, A, C, P2)
    P4 = intersect(P1, C, A, P2)

    straight_line(P1, A, 'red')
    straight_line(P1, C, 'red')

    straight_line(P2, A, 'green')
    straight_line(P2, C, 'green')

    dashed_line(P1, P2, 'blue')
    dashed_line(P3, P4, 'blue')

    graphics()

ctrl_pressed = False
def keypress(event):
   global ctrl_pressed
   if event.key == 'ctrl':
       ctrl_pressed = True

def keyrelease(event):
   global ctrl_pressed
   if event.key == 'ctrl':
       ctrl_pressed = False

def onpress(event):
    global P1, P2, P3, P4
    if ctrl_pressed:
        if event.button is MouseButton.LEFT:
            P1 = (event.xdata, event.ydata)
        elif event.button is MouseButton.RIGHT:
            P2 = (event.xdata, event.ydata)
    else:
        if event.button is MouseButton.LEFT:
            P3 = (event.xdata, event.ydata)
        elif event.button is MouseButton.RIGHT:
            P4 = (event.xdata, event.ydata)

    if event.button is MouseButton.MIDDLE:
        print('Not implemented')
    if event.key == 'q':
        game_select()
        return
    run_game(game)

game = 'quad'
def run_game(game):
    plt.clf()
    if game == "pov":
        perspective()
    if game == "quad":
        quadrilateral()
    elif game == "trip":
        triangle()
    else:
        game_select()
        return
    graphics()

def game_select():
    print(
    "Play with\n"
        "- pov: Quadrilateral in perspective\n"
        "- quad: Define quadrilateral in perspective\n"
        "- trip: Define triangle\n")
    global game
    game = input("Select game: ")
    run_game(game)

plt.connect('button_press_event', onpress)
plt.connect('key_press_event', keypress)
plt.connect('key_release_event', keyrelease)
run_game(game)
input("Hold here!")