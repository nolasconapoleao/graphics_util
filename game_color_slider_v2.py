import numpy as np
import cv2
import math
import random

def nothing(x):
    pass

color_target = [random.randint(1,180), random.randint(1,255), random.randint(1,255)]
def drawfunction(event,x,y,flags,param):
    global color_target
    if event == cv2.EVENT_RBUTTONDOWN:
        cv2.setTrackbarPos('H','Image', color_target[0])
        cv2.setTrackbarPos('S','Image', color_target[1])
        cv2.setTrackbarPos('V','Image', color_target[2])
    elif event == cv2.EVENT_LBUTTONUP:
        color_target = (random.randint(1,180), random.randint(1,255), random.randint(1,255))


img = np.zeros((510,1550,3), np.uint8)
cv2.namedWindow('Image', cv2.WINDOW_GUI_NORMAL)
cv2.setMouseCallback('Image',drawfunction)

cv2.createTrackbar('H', 'Image', 0,   179, nothing)
cv2.createTrackbar('S', 'Image', 255, 255, nothing)
cv2.createTrackbar('V', 'Image', 255, 255, nothing)

while(True):
    h = cv2.getTrackbarPos('H','Image')
    s = cv2.getTrackbarPos('S','Image')
    v = cv2.getTrackbarPos('V','Image')

    # Draw hue square
    for x in range(510):
        for y in range(510):
            img[x,y] = [h, y/2, (510-x)/2]

    # Draw saturation circle
    for x in range(510):
        for y in range(520,1030):
            center = (255, 775)
            dist = math.dist((x,y),center)
            angle = (np.atan2(y-765, x-255) * 90 / np.pi) + 135
            if dist < 255:
                img[x,y] = [angle, s, dist]
            else:
                img[x,y] = [h,s,v]

    # Draw value circle
    for x in range(510):
        for y in range(1040,1550):
            center = (255, 1295)
            dist = math.dist((x,y),center)
            angle = (np.atan2(y-1295, x-255) * 90 / np.pi) + 135
            if dist < 255:
                img[x,y] = [angle, dist, v]
            else:
                img[x,y] = [color_target[0], color_target[1], color_target[2]]

    img = cv2.cvtColor(img, cv2.COLOR_HSV2BGR)
    cv2.imshow('Image',img)
    k = cv2.waitKey(1)
    if k == ord('q'):
        cv2.destroyAllWindows()
        break
