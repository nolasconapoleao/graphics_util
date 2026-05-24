import cv2
import numpy as np
from pathlib import Path
from itertools import chain

def lockin_hue(rgb_img):
    hsv_img = cv2.cvtColor(rgb_img, cv2.COLOR_RGB2HSV)
    width, height = rgb_img.shape[:2]
    for k in range(width): 
        for l in range(height):
            hsv_img[k,l,1] = 255
            hsv_img[k,l,2] = 255
    return cv2.cvtColor(hsv_img, cv2.COLOR_HSV2RGB)

def lockin_saturation(rgb_img):
    hsv_img = cv2.cvtColor(rgb_img, cv2.COLOR_RGB2HSV)
    width, height = rgb_img.shape[:2]
    for k in range(width): 
        for l in range(height):
            hsv_img[k,l,0] = 255
            hsv_img[k,l,2] = 255-hsv_img[k,l,1]
            hsv_img[k,l,1] = 0
            
    return cv2.cvtColor(hsv_img, cv2.COLOR_HSV2RGB)

def lockin_value(rgb_img):
    hsv_img = cv2.cvtColor(rgb_img, cv2.COLOR_RGB2HSV)
    width, height = rgb_img.shape[:2]
    for k in range(width): 
        for l in range(height):
            hsv_img[k,l,0] = 255
            hsv_img[k,l,1] = 0
    return cv2.cvtColor(hsv_img, cv2.COLOR_HSV2RGB)

def remove_hue(rgb_img):
    hsv_img = cv2.cvtColor(rgb_img, cv2.COLOR_RGB2HSV)
    width, height = rgb_img.shape[:2]
    for k in range(width): 
        for l in range(height):
            hsv_img[k,l,0] = 0
    return cv2.cvtColor(hsv_img, cv2.COLOR_HSV2RGB)

def remove_saturation(rgb_img):
    hsv_img = cv2.cvtColor(rgb_img, cv2.COLOR_RGB2HSV)
    width, height = rgb_img.shape[:2]
    for k in range(width): 
        for l in range(height):
            hsv_img[k,l,1] = 255
            
    return cv2.cvtColor(hsv_img, cv2.COLOR_HSV2RGB)

def remove_value(rgb_img):
    hsv_img = cv2.cvtColor(rgb_img, cv2.COLOR_RGB2HSV)
    width, height = rgb_img.shape[:2]
    for k in range(width): 
        for l in range(height):
            hsv_img[k,l,2] = 255
    return cv2.cvtColor(hsv_img, cv2.COLOR_HSV2RGB)

def onPress(event,x,y,flags,param):
    global imageidx, levels
    if event == cv2.EVENT_LBUTTONDOWN:
        imageidx-=1
        paint()
    elif event == cv2.EVENT_RBUTTONUP:
        imageidx+=1
        paint()
    elif event == cv2.EVENT_MOUSEWHEEL:
        global edit_mode
        if flags > 0:
            edit_mode += 1
        else:
            edit_mode -= 1
        edit_mode = max(1,min(edit_mode,3))
        paint()


# Scan image list
image_paths = []
img_dir = ""

jpg_paths = Path(img_dir).glob("*.jpg")
png_paths = Path(img_dir).glob("*.png")
webp_paths = Path(img_dir).glob("*.webp")
image_paths = list(chain(jpg_paths, png_paths, webp_paths))

imageidx = -1
edit_mode = 1
cv2.namedWindow('Image', cv2.WINDOW_GUI_NORMAL)
cv2.setMouseCallback('Image', onPress)

def paint():
    rgb_img = cv2.imread(image_paths[imageidx])
    if edit_mode == 1: # Lockin mode
        row1 = np.hstack((rgb_img, lockin_hue(rgb_img)))
        row2 = np.hstack((lockin_saturation(rgb_img), lockin_value(rgb_img)))
        split = np.vstack((row1, row2))
    elif edit_mode == 2: # Remove mode
        row1 = np.hstack((rgb_img, remove_hue(rgb_img)))
        row2 = np.hstack((remove_saturation(rgb_img), remove_value(rgb_img)))
        split = np.vstack((row1, row2))
    elif edit_mode == 3: # All modes
        row1 = np.hstack((lockin_hue(rgb_img), ))
        row2 = np.hstack((remove_hue(rgb_img), remove_saturation(rgb_img), remove_value(rgb_img)))
        split = np.vstack((row1, row2))

    cv2.imshow('Image', split)

    k = cv2.waitKey(0)
    if k == ord("q"):
        cv2.destroyAllWindows()

paint()