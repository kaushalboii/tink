"""Keyframed local editing handles and seeded brush/particle accents."""
from functools import lru_cache
import json
from pathlib import Path

import cv2 as cv
import numpy as np

from .timeline import W, H


@lru_cache(maxsize=1)
def controls():
    file = Path("private/direction.json")
    return json.loads(file.read_text(encoding="utf8")) if file.exists() else {}


def spline(keys, frame):
    """Interpolate irregularly timed poses with ease at extreme positions."""
    from scipy.interpolate import PchipInterpolator
    k = np.asarray(keys, np.float32)
    return PchipInterpolator(k[:,0], k[:,1:])(frame)


def pose(plates, n):
    # These pins edit the actual drawing before rasterization. Keep the
    # boundary fixed with a compactly supported falloff.
    for item in controls().get("pins", []):
        keys = item["keys"]
        if keys[0][0] <= n <= keys[-1][0]:
            x, y, r, dx, dy, angle = spline(keys, n)
            ox, oy = x*16, y*16
            for plate in plates:
                pts = plate.points
                selected = (abs(pts[:,0]-ox)<r*16)&(abs(pts[:,1]-oy)<r*16)
                q = pts[selected] - [ox,oy]
                w = np.clip(1-(q*q).sum(axis=1)/(r*16)**2, 0,1)**2
                offset = (q[:,::-1]*[-angle,angle] + [16*dx,16*dy])*w[:,None]
                pts[selected] += np.rint(offset).astype(pts.dtype)


@lru_cache(maxsize=1)
def motes():
    rng = np.random.default_rng(7107)
    return rng.uniform(0,1,(7,340))


def light(rgb, n):
    if not 585 <= n < 634:
        return
    # Motes follow a continuous converging spiral in manuscript space.
    age = (n-585)/49
    seed,phase,rate,flicker,size,rise,hue = motes()
    radius = (110 + seed*635) * (1-.3*age)
    angle = 2*np.pi*phase + (.35+rate)*age*1.9
    x = 615 + radius*np.cos(angle)
    y = 370 + .57*radius*np.sin(angle) - rise*age*80
    intensity = (np.sin(age*np.pi)**.45)*(0.5+0.5*np.sin(12*age+flicker*6.28))**2
    layer = np.zeros((H,W), np.uint8)
    for i in np.flatnonzero((x>0)&(x<W)&(y>0)&(y<H)&(intensity>.035)):
        cv.circle(layer,(round(x[i]*16),round(y[i]*16)),round(5+18*size[i]**3),
                  round(104*intensity[i]),-1,cv.LINE_AA,4)
    halo = cv.GaussianBlur(layer,(13,13),2.3)
    add = cv.addWeighted(layer,.9,halo,2.6,0)
    rgb[:] = cv.add(rgb, cv.merge((add,cv.convertScaleAbs(add,alpha=.84),cv.convertScaleAbs(add,alpha=.55))))


def accents(rgb, n):
    """Local improvements to keyline contrast on fine hair, faces and hands."""
    for k in controls().get("focus", []):
        if k["keys"][0][0] <= n <= k["keys"][-1][0]:
            x,y,r,gain = spline(k["keys"], n)
            l, t = max(0,int(x-r)), max(0,int(y-r))
            crop = rgb[t:int(y+r),l:int(x+r)]
            v,u = np.ogrid[:crop.shape[0],:crop.shape[1]]
            weight = np.maximum(0,1-((u+l-x)**2+(v+t-y)**2)/r**2)**2
            edge = crop.astype(np.float32) - cv.GaussianBlur(crop,(5,5),.95)
            crop[:] = np.clip(crop+edge*(gain*weight[...,None])+.5,0,255)
    light(rgb,n)
    return rgb
