#! /usr/bin/env python
import itertools
import os

import cv2
import numpy as np

input_dir = ''
output_dir = 'out/'

def save_collage(image_list, output_file):
    imgs = [cv2.imread(input_dir+i) for i in image_list]

    if any(i.shape != imgs[0].shape for i in imgs[1:]):
        raise ValueError('Not all images have the same shape.')

    img_h, img_w, img_c = imgs[0].shape

    m_x = 0
    m_y = 0

    imgmatrix = np.zeros((img_h * h + m_y * (h - 1),
                          img_w * w + m_x * (w - 1),
                          img_c),
                         np.uint8)
    imgmatrix.fill(255)

    positions = itertools.product(range(w), range(h))
    for (x_i, y_i), img in zip(positions, imgs):
        x = x_i * (img_w + m_x)
        y = y_i * (img_h + m_y)
        imgmatrix[x:x+img_w, y:y+img_h, :] = img
        cv2.imwrite(output_file+'.png', imgmatrix)


if __name__=='__main__':
    w = 4
    h = 4

    input_imgs = [file for file in os.listdir(input_dir) 
              if file.lower().endswith('.png')]
    sorted_list = sorted(input_imgs)

    os.makedirs(output_dir, 511, True)
    save_collage(sorted_list[0:16],  output_dir+'y0')
    save_collage(sorted_list[16:32], output_dir+'y15')
    save_collage(sorted_list[32:48], output_dir+'y30')
    save_collage(sorted_list[48:64], output_dir+'y45')
