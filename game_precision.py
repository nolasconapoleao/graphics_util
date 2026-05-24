import math
import numpy as np
import cv2

expect = 0
img = []

def check_response():
    k=cv2.waitKey(0)
    if k==ord('q'):
        cv2.destroyAllWindows()
        game_select()

def drawfunction(event,x,y,flags,param):
    center = (0, 0)
    center_text = (0,30)
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.rectangle(img, center, (120, 40),(255,255,255),-1)
        cv2.putText(img,f"{expect:.2f}", center_text, cv2.FONT_HERSHEY_PLAIN, 2, 0)
        cv2.imshow("Image", img)
    elif event == cv2.EVENT_LBUTTONUP:
        run_game(game)

def graphics():
    cv2.namedWindow('Image')
    cv2.setMouseCallback('Image',drawfunction)
    cv2.imshow("Image", img)

def gen_angle_intersect():
    pointA = np.random.randint(1, 750, 2)
    pointB = np.random.randint(1, 750, 2)
    pointC = np.random.randint(1, 750, 2)
    pointD = np.random.randint(1, 750, 2) # make easier by setting this to origin

    global img
    img = np.zeros((750,750,3),np.uint8)
    cv2.line(img,pointA,pointB,(255,255,255),5)
    cv2.line(img,pointC,pointD,(255,0,0),5)

    cos_theta = np.dot(pointB-pointA, pointD-pointC) / (np.linalg.norm(pointB-pointA) * np.linalg.norm(pointD-pointC))
    global expect
    expect = math.degrees(np.arccos(np.clip(cos_theta, -1.0, 1.0)))
    if expect > 90:
        expect = 180 - expect
    graphics()
    check_response()

def gen_angle():
    pivot = np.random.randint(1, 750, 2) # make easier by setting this to origin
    pointA = np.random.randint(1, 750, 2)
    pointB = np.random.randint(1, 750, 2)

    global img
    img = np.zeros((750,750,3),np.uint8)
    cv2.line(img,pivot,pointA,(255,255,255),5)
    cv2.line(img,pivot,pointB,(255,0,0),5)

    cos_theta = np.dot(pointA-pivot, pointB-pivot) / (np.linalg.norm(pointA-pivot) * np.linalg.norm(pointB-pivot))
    global expect
    expect = math.degrees(np.arccos(np.clip(cos_theta, -1.0, 1.0)))
    graphics()
    check_response()

def gen_length():
    pointA = np.random.randint(1, 750, 2) # make easier by setting this to origin
    pointB = np.random.randint(1, 750, 2)

    global img
    img = np.zeros((750,750,3),np.uint8)
    cv2.line(img,(350, 350),(350, 450),(255,255,255),5)
    cv2.line(img,pointA,pointB,(255,0,0),5)

    global expect
    expect = np.linalg.norm(pointB-pointA)/100
    graphics()
    check_response()

game = ''
def run_game(game):
    if game == "angle":
        gen_angle()
    if game == "angle_int":
        gen_angle_intersect()
    elif game == "length":
        gen_length()
    else:
        game_select()

def game_select():
    print(
    "- Angles\n"
        "angle: Write angle in degrees\n"
        "angle_int: Calculate the smallest angle\n"
    "- Number\n"
        "length: Measure length given baseline\n")
    global game
    game = input("Select game: ")
    run_game(game)

game_select()
