"""The upper wind, the four pursuing heads, and their dissolution into paper."""
from math import sin, cos
from random import Random

import cv2 as cv
import numpy as np
from xcm.engine import canvas as sk
from xcm.engine.brush import key, ease, place, box
from ..characters.chimera import dragon, lion
from ..characters.flight import departure, dive, radiance_origin
from ..characters.strokes import K, W, hair, mark, wash
from .reed import fill, loaded, mist, spray, wash as cloud


def _sky(c, n):
    t = (n-3258)/30
    u = ease((n-3261)/17)
    if n<3258:
        u = 1
    box(c,0,0,1280,540,wash(163,-52,212,566,0x1D1A20,0x787372,0xC1BCBC,0xEFEAEA))
    cloud(c,34,K,109,-178-57*t,-99+17*t,1886,925)
    cloud(c,81,W,63,-368+62*t,-269+27*t,1771,957)
    mist(c,175,-56,1175,484,K,89)
    # Low distant ridges recede into the same mist as the roofs in the valley.
    rng = Random(57)
    for i in range(13):
        x = rng.uniform(-54,1370)-18*t
        y = rng.uniform(291,446)+23*t
        size = rng.uniform(.44,1.23)
        with place(c,x,y,size):
            mark(c, "-225 94 Q-115 66 -53 2 L-31 0 Q-6 -52 19 -23 L41 8 "
                 "Q78 1 83 44 Q177 49 242 112Z", wash(0,-20,0,96,0x544E52,0xF7F3F3), a=85)
            for j in range(5):
                hair(c,(14+j,1,11-j,24,31+j*3,46,21+j*12,72),K,3+j*3,1,24)
        mist(c,x,y+36,198*size,84*size,W,134)
    cloud(c,47,0xE6E2E2,73,-423+31*t,-272+32*t,1933,933)
    if n>=3258:
        # Wind shears narrow banks across the more distant, slow mountain wash.
        # The near valley clears first, leaving a dark bank above the pursuers.
        for j in range(13):
            x = 182+126*j-340*t
            y = 78+241*sin(j*2.1)+102*t
            with place(c,x,y,1,-24):
                mist(c,0,0,310,51+17*cos(j),W,134)
                for k in range(6):
                    d=16*sin(j+.9*k)
                    mist(c,-243+81*k,19*cos(k+j)+d,117,28+9*cos(k),W,75)
        mist(c,517,-92,984,456,0x0A080B,183)
        cloud(c,118,0x18141A,109,451-111*t,-634+74*t,1698,978)
    if u<1:
        box(c,0,0,1280,540,0xA9A2A0,226*(1-u))
    # A gust crosses above the valley. Break the leading edge with smaller curls.
    force = ease((n-3281)/16)
    if force:
        for i in range(22):
            x = 1371-878*force+549*sin(i*7.12)-51*t
            y = 126+192*sin(i*2.87-1.2*t)
            w = 47+55*abs(cos(i))
            hair(c,(x+572,y-172,x+87,y-201,x+391,y-103,x-103,y+144),
                 W,w*1.4,2,18*force)
            for j in range(3):
                mist(c,x+j*83,y-54*j,w*1.44,w*.57,W,81*force)
        cloud(c,81,0x343033,65*force,-121-105*t,-230+36*t,2131,974)
    if n>=3263:
        storm = ease((n-3263)/13)
        spray(c,91,1322-336*storm,43+27*t,218,104,373,5,K,209*storm)
        spray(c,26,1196-342*storm,174+19*t,251,171,440,4,W,180*storm)


def _heads(c, n):
    # Scale and depth change independently as the camera retreats. Each snout
    # has its own entrance, vertical arc, jaw rhythm and vortex of black pigment.
    t = n-3270
    for i,(start,end,x,y,s,colour) in enumerate((
            (3284,3318,482,64,1.78,0xBD9249),
            (3285,3306,667,252,.94,0xBA5148),
            (3270,3298,765,179,2.1,0x9855C9),
            (3273,3302,922,241,2.96,0x62BDD6))):
        if n<=start:
            continue
        p = 1-(1-min(1,(n-start)/(end-start)))**2
        x += (1416-x)*(1-p)-max(0,n-end)*(2.8+i*.51)
        y += -(1-p)*(111+38*i)+13*sin(.15*t+i*3)
        s *= .76+.24*p
        jaw = .8+.16*sin(.18*t+i*1.39)
        angle = -6+6*sin(i*1.03+t*.097)
        with place(c,x,y,s):
            for j in range(12):
                h = -65+62*sin(3.82*j+.14*t)
                hair(c,(56,h,101,h+43,168+24*cos(j),h-79,397,h-141+32*sin(j)),
                     K if j%3 else 0x3B383B,28,2,134 if i else 60)
        if i==1:
            lion(c,x,y,s,jaw=jaw,angle=angle,shadow=.32)
        else:
            dragon(c,x,y,s,jaw=jaw,angle=angle,colour=colour,third=i==3)
        for j in range(7):
            a = j*1.27+.06*t
            off = s*(36+18*cos(1.6*j))
            mist(c,x+34+off*cos(a),y+off*sin(a),.92*off,.43*off,
                 K if j%3 else 0x89838A,68)
        spray(c,52+i,x+68,y+19,91,88,188,6,K,143 if i else 82)
        mist(c,x+97,y+4,257,164,0x757174,(138,41,19,12)[i])
        if i==0:
            mist(c,x+29,y+22,379,208,0x918E8C,164)
    if n>=3280:
        # Near wisps pass under the jaws, lagging behind the high gust.
        for i in range(11):
            u = ease((n-3277-i*.9)/16)
            dx = 1378-677*u+117*sin(i*3.7+.14*t)
            dy = 282+86*cos(i*4.56+.08*t)
            hair(c, (dx+608,dy-65,dx+394,dy-88,dx+297,dy-97,dx,dy+169), W,82,2,27*u)
            mist(c, dx+78,dy+110,102,65,W,69*u)
        cloud(c,22,0x171419,90,361-7*t,-144+2*t,1377,856)
        spray(c,69,1244-4*t,416,118,69,383,8,K,170*ease((n-3280)/13))


def _front(c,n,w):
    """A bright wet centre pushes an uneven tide line through the black cloud."""
    for layer, (scale, opacity) in enumerate(((1.22,57),(1.08,105),(1,255))):
        edge = []
        for side in (-1,1):
            for i in range(-156, 378):
                x = (i if side<0 else 221-i)*4
                f = x*.013+side*5.3+.08*(n-3322)
                billow = (.132*sin(f)+.067*cos(2.74*f)+.043*sin(f*5.61)
                          +.039*cos(8.8*f+layer*.51)+.017*sin(17.6*f))
                radius = w*scale*(1+billow)*(.89+side*.13+.00018*x)
                # Roll the rear edge back round the hand.
                if x<0:
                    radius *= max(0,1-(x/(1.13*w))**2)**.5
                edge.append((x+min(w*.21,14)*cos(f*4),side*radius))
                if not layer and i%4==0 and radius>9:
                    r = min(54,radius*.23)
                    mist(c,x,side*radius*.84,r*1.83,r*1.37,W,156)
        fill(c,edge,W,opacity)


def _light(c, n):
    # Light reaches the far edge in two exposures. It breaks down the ink
    # along its path, then bleeds sideways in overlapping pools.
    extent = key(n,(3312,0),(3313,.84),(3314,1))
    w = key(n,(3312,1),(3316,3),(3319,14),(3321,32),(3324,156),(3328,323),(3337,712))
    rng = Random(688)
    with place(c,*radiance_origin(n),1,-23.6):
        if n>=3314:
            for i in range(39):
                x = rng.uniform(143,998)
                r = rng.uniform(38,102)*ease((n-3313)/7)
                y = rng.uniform(-60,44)
                mist(c,x,y,r*1.5,r,0x17151A,143)
                for k in range(3):
                    d = (k-1)*.7*r
                    mist(c,x+d,y+sin(i+k+n*.27)*r*.68,r*.38,r*.43,K,183)
                    hair(c,(x+d,y,x-r,y+d,x+r,y-r,x+d-r,y+d-r),K,r*.38,2,96)
                spray(c, 67+i, x,0,36,23,27,r*.08,K,194)
        if n>=3320:
            _front(c,n,w)
        if n>=3324:
            return
        for i in range(14):
            y = w*sin(i*3.65)
            x = i*38
            hair(c,(x,0,x+51,y,627,y*1.7,1084*extent,y*2.3),W,1.6+i%2,1,180)
        for j in range(9):
            curve = []
            for i in range(42):
                u = i/41
                y = w*(.16*sin(11*u+j)+.13*cos(26*u+j*.78+(n-3314)*.34))
                curve.append((u*1152*extent-w*.87,y,w*(.11+u*.84)))
            loaded(c,curve,W,93 if j else 252,j,3)
        for i in range(36):
            x = i*31*extent-w*.61
            r = w*rng.uniform(.32,1.02)
            y = r*(.5-rng.random())
            mist(c,x,y,r*1.15+21,r*1.39+7,W,79)
            spray(c,230+i,x,y,37,r+1,18,1.7,W,196)


def finish(c, n):
    _sky(c,n)
    if n<3258:
        # Integrate over the shutter only while the head races past the lens.
        speed = key(n,(3230,0),(3234,16),(3239,0),(3255,0),(3257,41))
        if speed<1:
            dive(c,n)
        else:
            scale = 1 if c.image.width()==1280 else 2
            board = sk.Surface(1280*scale,540*scale)
            painter = board.getCanvas()
            painter.scale(scale,scale)
            dive(painter,n)
            image = board.makeImageSnapshot()
            rgba = np.frombuffer(image.bits(),np.uint8).reshape(540*scale,1280*scale,4)
            # Blur premultiplied colour and coverage together before captions.
            cv.blur(rgba,(round(speed*scale),max(1,round(.17*speed*scale))),dst=rgba)
            c.drawImageRect(image,sk.Rect.MakeWH(1280,540))
    else:
        departure(c,n)
        _heads(c,n)
        if n>=3313:
            _light(c,n)
            box(c,0,0,1280,540,W,255*ease((n-3325)/10))
