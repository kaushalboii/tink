"""Rasterize layered drawings with rounded brush contours and separate pigments."""
import cv2 as cv
import numpy as np
from .timeline import H, W
from .paper import diffuse


def rounded(points, sizes):
    # Two samples of a quadratic corner cut. Keep intentional sharp tips.
    ends = sizes.cumsum()-1
    starts = np.r_[0, ends[:-1]+1]
    before, after = np.roll(points, 1, 0), np.roll(points, -1, 0)
    before[starts], after[ends] = points[ends], points[starts]
    handles = np.stack((before-points, after-points), 1)
    cut = np.clip(handles//8, -14, 14)
    cut[(points[:,0] < 1) | (points[:,0] >= W*16) | (points[:,1] < 1) | (points[:,1] >= H*16)] = 0
    return (points[:,None,:] + cut).reshape(-1, 2)


def draw(plates, scale=2):
    y = np.full((H*scale, W*scale), 255, np.uint8)
    planes = [y, np.full((H,W),128,np.uint8), np.full((H,W),128,np.uint8)]
    for p in plates:
        s = scale if p.channel == 0 else 1
        points = rounded(p.points.astype(np.int32, copy=False), p.sizes)*s - 8
        rings = []
        start = 0
        for length in p.sizes.tolist():
            end = start + 2*length
            rings.append(points[start:end])
            start = end
        cv.fillPoly(planes[p.channel], rings, int(p.tone), shift=4)
    if scale > 1:
        y = cv.resize(y, (W, H), interpolation=cv.INTER_AREA)
    for i in (1, 2):
        planes[i] = cv.GaussianBlur(planes[i], (11,11), 2.15)
    planes[0] = diffuse(y)
    return cv.cvtColor(cv.merge(planes), cv.COLOR_YCrCb2RGB)

