"""Stationary absorbent paper with a shallow fibre relief and a soft capillary fringe."""
from functools import lru_cache

import cv2 as cv
import numpy as np


@lru_cache(maxsize=1)
def stock(w, h):
    rng = np.random.default_rng(91371)

    def field(dx, dy):
        small = rng.standard_normal((round(h/dy), round(w/dx)), dtype=np.float32)
        return cv.resize(small, (w,h), interpolation=cv.INTER_CUBIC)

    tooth = field(2.9, 1.6)
    relief = .55 * tooth + 1.04 * field(13, 2) + 2.45 * field(27, 31) + 1.2 * field(151, 126)
    # Add paper variation once to the three channels equally. Long fibres compress well.
    delta = np.rint(relief).astype(np.int16)
    sx = np.arange(w,dtype=np.float32)[None,:] + .37*tooth + .43*field(9,8)
    sy = np.arange(h,dtype=np.float32)[:,None] + .32*field(4,3) + .47*field(9,8)
    return *cv.convertMaps(sx,sy,cv.CV_16SC2), delta


def finish(rgb, tile=512):
    h,w = rgb.shape[:2]
    xy, fraction, grain = stock(w,h)
    warped = cv.remap(rgb, xy, fraction, cv.INTER_LINEAR, borderMode=cv.BORDER_REPLICATE)
    # An overlapping wet edge under the sharper nib. Work in bounded tiles.
    for y in range(0,h,tile):
        for x in range(0,w,tile):
            left,top=max(0,x-4),max(0,y-4)
            part = warped[top:y+tile+4,left:x+tile+4]
            haze = cv.GaussianBlur(part, (9,9), 1.65)
            dst = rgb[y:y+tile,x:x+tile]
            dh,dw = dst.shape[:2]
            b = np.s_[y-top:y-top+dh,x-left:x-left+dw]
            cv.addWeighted(part[b],.84,haze[b],.16,0,dst)
            tone = grain[y:y+dh,x:x+dw]
            cv.add(dst,cv.merge((tone,tone,tone)),dst=dst,dtype=cv.CV_8U)
    return rgb
