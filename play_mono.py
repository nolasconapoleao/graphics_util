import cv2
from itertools import chain
import numpy as np
from pathlib import Path

imageidx = -1
levels = 1

def thresholding(img, lvls):
    div = int(np.ceil(255 / (lvls+1)))
    mult = int(np.floor(255 / lvls))
    norm = [mult * np.floor((i)/div) for i in img]
    out = np.array(norm, dtype = np.uint8)
    return cv2.cvtColor(out, cv2.COLOR_GRAY2BGR)

def onPress(event,x,y,flags,param):
    global imageidx, levels
    if event == cv2.EVENT_LBUTTONDOWN:
        imageidx-=1
        paint()
    elif event == cv2.EVENT_RBUTTONUP:
        imageidx+=1
        paint()
    elif event == cv2.EVENT_MOUSEWHEEL:
        if flags > 0:
            levels+=2
        else:
            if levels > 1:
                levels-=2
        paint()

# Scan image list
image_paths = []
img_dir = ""

jpg_paths = Path(img_dir).glob("*.jpg")
png_paths = Path(img_dir).glob("*.png")
webp_paths = Path(img_dir).glob("*.webp")
image_paths = list(chain(jpg_paths, png_paths, webp_paths))

cv2.namedWindow('Image', cv2.WINDOW_GUI_NORMAL)
cv2.setMouseCallback('Image', onPress)

def paint():
    img = cv2.imread(image_paths[imageidx], cv2.IMREAD_GRAYSCALE)

    norm = thresholding(img, levels)
    norm_plus = thresholding(img, levels+1)

    split = np.hstack((norm, norm_plus))
    cv2.imshow('Image', split)

    k=cv2.waitKey(0)
    if k==ord('q'):
        cv2.destroyAllWindows()

paint()
