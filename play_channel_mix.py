import cv2
import numpy as np
from pathlib import Path
from itertools import chain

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
img_dir = "/home/nolasco/Pictures/screenshot"

jpg_paths = Path(img_dir).glob("*.jpg")
png_paths = Path(img_dir).glob("*.png")
webp_paths = Path(img_dir).glob("*.webp")
image_paths = list(chain(jpg_paths, png_paths, webp_paths))

imageidx = -1
levels = 1
cv2.namedWindow('Image', cv2.WINDOW_GUI_NORMAL)
cv2.setMouseCallback('Image', onPress)
rgb_img = cv2.imread(image_paths[imageidx])

def paint():
    img = cv2.imread(image_paths[imageidx], cv2.IMREAD_GRAYSCALE)
    img2 = cv2.imread(image_paths[imageidx+1], cv2.IMREAD_GRAYSCALE)
    img3 = cv2.imread(image_paths[imageidx+2], cv2.IMREAD_GRAYSCALE)

    img = thresholding(img, levels)
    img2 = thresholding(img2, levels)
    img3 = thresholding(img3, levels)

    width, height = img.shape[:2]
    width2, height2 = img2.shape[:2]
    width3, height3 = img3.shape[:2]

    #Initialize output image
    out = np.zeros((width,height,3),np.uint8)
    for k in range(min(width, width2, width3)):
        for l in range(min(height, height2, height3)):
                out[k,l] = [img[k,l,0], img2[k,l,1], img3[k,l,2]]
    cv2.imshow("Image", out)

    k=cv2.waitKey(0)
    if k==ord('q'):
        cv2.destroyAllWindows()

paint()
