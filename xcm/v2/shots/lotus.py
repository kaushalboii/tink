"""The white stroke rolls into a river of lotus flowers. The first two
blinks use the travel of the eyelid itself as a cut to a nearer distance.
"""
from math import cos, sin, pi
from random import Random
from functools import lru_cache

import cv2 as cv
import numpy as np

from xcm.engine import canvas as sk
from xcm.engine.brush import key, place
from ..characters.pond import discovery, reaching

from .reed import (K, W, at, blade, ease, fill, grad, line, loaded, mist,
                   orb, phase, shape, sheet, spray, wash, wet)


def _river(c,n):
    grad(c,[0xd1cdcd,0xe1dddc])
    wash(c,13,W,67)
    if n < 1353:
        # Carry a dry nib into three progressively wider bends. Pressure is
        # vertical across the field so the fibres cannot fold at a tight turn.
        y = key(n,(1281,613),(1290,419),(1297,332),(1305,245),(1317,209),
                (1325,144),(1332,111),(1337,29),(1343,-418))
        x = 640+53*ease(n,1299,1314)
        w = 19-16*ease(n,1281,1304)
        if n<1325:
            opacity=255*(1-ease(n,1310,1325))
            loaded(c,[(x-7*sin(i*.061),-70+(y+70)*i/38,w) for i in range(39)],
                   W,opacity,26,11)
        if n<1296:
            orb(c,640,291+11*(n-1280),8,13,K,130)
        spread=1+.41*ease(n,1317,1336)
        vanish=ease(n,1324,1332)
        curves = [
            ((0,0),(0,28),(289,11),(289,55),w,15,1288,1303),
            ((289-399*vanish,55-50*vanish),(289-529*vanish,91-71*vanish),
             (-314,80),(-314,146-41*vanish),15-14*vanish,32,1303,1320),
            ((-314,146-41*vanish),(-314,216-41*vanish),(289,170-32*vanish),
             (289,262-28*vanish),32,55,1320,1328),
            ((289,262-28*vanish),(289,345),(-510,398),(-640,686),55,178,1328,1334)]
        for j,(start,b,d,tip,r0,r1,on,off) in enumerate(curves):
            length=phase(n,on,off)
            if length==0:
                break
            if j==0 and vanish==1:
                continue
            rng=Random(191+j)
            curve=[]
            for i in range(101):
                t=length*i/100
                q=1-t
                a,h=(start[k]*q**3+3*b[k]*t*q*q+3*d[k]*t*t*q+tip[k]*t**3
                     for k in (0,1))
                pressure=(r0*q+r1*t)*(1+.04*sin(24*t)+.03*sin(73*t))
                u=x+spread*a
                v=y+h*(1+.25*ease(n,1331,1337))
                curve.append((u,v,pressure))
            fade=255*(1-ease(n,1324,1327)) if j==0 else 255
            def fibre(offset):
                return [(a,h+radius*(offset+rng.uniform(-.034,.034))) for a,h,radius in curve]
            fill(c,fibre(1)+fibre(-1)[::-1],W,fade)
            orb(c,u,v,pressure*.64,pressure,W,fade)
            for i in range(21):
                start=rng.randrange(32)
                offset=rng.uniform(-1.13,1.13)
                line(c,fibre(offset)[start:rng.randint(70,101)],rng.uniform(.5,3),
                     W if abs(offset)>.75 else 0xbdb3c1,fade*(.52 if abs(offset)>.75 else .05))
            spray(c,82+j,u,v,pressure*.88,pressure*.81,126,3,W,fade*.61)
        sheet(c,W,255*ease(n,1335,1346))
    else:
        sheet(c,W)
    if n<1342:
        return
    speed = phase(n,1344,1408)
    rng=Random(32)
    for i in range(45):
        x = rng.uniform(-700,1960)
        length = ((i*.21-speed*1.73)%1.0)*.73+.45
        a = 651+(x-651)*length
        y = -157+length*1039
        blade(c,605-.37*(1-speed)*(x-635),-93,676+(a-582)*.25-410*(1-speed),245,
              a,y,24,0xe2dfdf,rng.randint(14,69))
    for side in (-1,1):
        path = []
        for i in range(42):
            u = i/41
            path.append((640+side*508*u,23+637*u,8+18*u))
        loaded(c,path,0xccc5c4,16,62+side,25)
    if n>1401:
        u=phase(n,1401,1479)
        s=1.54-.69*u
        c.drawImageRect(_margin(),sk.Rect.MakeXYWH(638-742*s,-931+898*u,1484*s,675*s),
                        None)
        mist(c,640,-72,651,291,W,172)


def _flower(c,x,y,s,turn,pink):
    at(c,x,y,s,turn)
    for i in range(7):
        at(c,0,0,.69+.21*sin(i*13),i*28-88)
        shape(c,(0,0,-27,-11,-13,-37,0,-47,17,-32,28,-17,0,0),
              W,255,1.3)
        blade(c,0,-2,2,-26,0,-47,16,0xbc465b,147 if pink else 46)
        blade(c,-3,-15,-4,-33,-2,-42,5,0xd52335,123 if pink else 11)
        blade(c,2,-3,9,-17,2,-31,3,K,118)
        c.restore()
    c.restore()


def _leaf(c,x,y,s,angle,seed):
    rng=Random(seed)
    at(c,x,y,s,angle)
    strength = rng.randint(103,199)
    for i in range(9):
        length=rng.uniform(.67,1.16)
        at(c,0,0,length,-119+i*33)
        shape(c,(0,0,-17,-13,-31,-57,-21,-70,-9,-83,-1,-70,3,-74,
                 23,-86,39,-32,0,0),K,strength)
        blade(c,-4,0,-15,-33,-8,-71,21,K,rng.randint(25,103))
        blade(c,-4,0,-13,-29,-2,-67,3,W,90)
        c.restore()
    for i in range(6):
        a=-1.3+i*.83
        blade(c,0,0,38*cos(a),43*sin(a),70*cos(a-.15),62*sin(a-.23),2,K,177)
    spray(c,seed,3,-4,43,24,86,4,W,195)
    spray(c,seed,17,12,76,49,77,3,K,143)
    c.restore()


@lru_cache(1)
def _margin():
    surface = sk.Surface(2226,1013)
    c = surface.getCanvas()
    c.scale(1.5,1.5)
    rng = Random(82)
    for i in range(96):
        u=i/96
        side = rng.choice((-1,1))
        y=87+u*536
        x=742+side*rng.uniform(64+225*u,816)
        s = (.18+u*.97)*rng.uniform(.51,1.16)
        blade(c,x+17*s,y+113*s,x+19*s,y-88*s,x,y-32*s,3*s,K,133)
        if i%7:
            _leaf(c,x,y,s,rng.uniform(-65,65),i)
        else:
            _flower(c,x,y-33*s,s,side*11,i%2)
    for x,y in ((462,432),(1118,319),(894,203),(288,636)):
        blade(c,x,y,x+12,y-132,x-47,y-157,3,K,248)
        _flower(c,x-47,y-157,1.38,17,True)
    return surface.makeImageSnapshot()


def _petals(c,x,y,s,angle,tint=84):
    # A side view of the flower. Outer petals have begun to turn down.
    rng=Random(x)
    with place(c,x,y,s,angle):
        for a,w,h,drop in ((-32,17,38,0),(19,18,45,0),(-6,15,48,3),
                           (-82,15,42,6),(73,15,44,5),(-18,16,34,3),(39,10,29,0)):
            at(c,0,drop,rng.uniform(.88,1.22),a+rng.uniform(-8,8))
            curl=rng.uniform(-12,12)
            shape(c,(0,0,-w,-5,-w,-h*.6,-4,-h*.81,-1,-h,curl,-h,curl,-h,
                     3,-h*.85,w,-h*.79,w*.68,-h*.41,w*.2,-2,4,-1,0,0),W,250,.94)
            blade(c,-2,-3,-w*.42,-h*.48,curl,-h,w*.61,0xC03958,tint)
            blade(c,1,-1,w*.7,-h*.48,w*.14,-h*.87,w*.54,0xD33B59,tint*.52)
            blade(c,0,-2,-w*.46,-h*.51,curl,-h*.92,1.46,K,127)
            c.restore()
        blade(c,-4,2,-1,0,6,2,3,K,211)


def _pad(c,x,y,s,angle,opacity):
    rng=Random(x*29+y)
    with place(c,x,y,s,angle):
        c.scale(1,rng.uniform(.58,1.03))
        for i in range(rng.randint(5,8)):
            with place(c,scale=rng.uniform(.69,1.21),angle=-118+37*i+rng.uniform(-13,13)):
                q=rng.uniform(-13,19)
                shape(c,(0,0,-13,-9,-45,-46,-19,-51,-7,-55,-16,-71,9,-63,
                         46,-57,26+q,-21,0,0),K,opacity*rng.uniform(.38,.65))
                blade(c,0,0,q,-33,-2,-63,23,K,opacity*.41)
                blade(c,0,-1,-5,-29,-4,-52,1,W,73)
                blade(c,0,-2,q,-41,15,-43,2,K,opacity)
        spray(c,22,1,-4,27,19,42,1.5,W,74)


@lru_cache(1)
def _hills():
    surface = sk.Surface(2064,912)
    c=surface.getCanvas()
    c.scale(1.5,1.5)
    grad(c,[0xf8f5ef,0xfffcfb,W])
    c.translate(48,34)
    rng=Random(867)
    # The near crags sit fully below the high crowns of the far bank.
    for j,(x,y,r,a) in enumerate(((339,142,100,20),(625,23,142,18),(734,-55,138,34),
                                 (1070,23,123,33),(213,26,147,67),(33,-34,116,84),
                                 (301,93,122,76),(884,155,123,78),(1297,21,95,34))):
        path=[(x-1.8*r,386)]
        for i in range(81):
            u=(i-40)/31
            q=y+317*min(1,1-cos(u*1.14))**.7+11*sin(u*9)+7*cos(u*21+j)+rng.uniform(-5,5)
            path.append((x+1.34*r*u,q))
        path.append((x+r*1.8,386))
        fill(c,path,0x645F64,a*.87)
        for i in range(64):
            b,d=path[rng.randint(1,78)]
            blade(c,b,d,b+rng.uniform(-67,28),d+82,b+rng.uniform(-70,70),345,
                  rng.uniform(5,43),K,rng.randint(5,26)*a/78)
        spray(c,j,x,y+78,r,61,95,5,K,a*.43)
    mist(c,632,302,1485,234,W,179)
    mist(c,710,355,1731,132,W,242)
    shape(c,(-90,352,213,309,304,374,524,332,711,290,708,384,1019,330,
             1117,301,1244,329,1360,310,1356,452,714,388,-88,411),K,87)
    blade(c,-104,360,241,330,420,359,32,K,51)
    blade(c,409,358,660,308,716,338,22,K,58)
    mist(c,632,425,1522,98,W,242)
    mist(c,824,435,639,99,W,215)
    # Clear a pool around the two sets of knees and keep loose foliage at its lip.
    for i in range(69):
        x,y=rng.uniform(-65,1327),rng.uniform(365,470)
        if 704<x<942 and y<446:
            continue
        blade(c,x-61,y+3,x+24,y-26,x+48,y+5,rng.uniform(5,18),K,rng.randint(11,35))
        blade(c,x-28,y+7,x+22,y+5,x+74,y+9,5,K,rng.randint(7,21))
    for i in range(124):
        x,y=rng.uniform(-53,1339),rng.uniform(369,613)
        if 690<x<960 and y<491:
            continue
        scale=(y-352)/223
        _pad(c,x,y,rng.uniform(.13,.24)+.57*scale,rng.randint(-92,75),62+68*scale)
    for x,y,s,t in ((61,436,1.1,-13),(298,452,1.25,-63),(438,643,1.3,31),
                    (1261,531,1.17,22),(1316,408,1.47,-13),(212,585,1.34,27),
                    (376,591,1.21,34),(69,578,2.77,16),(1379,569,2.72,-4)):
        _pad(c,x,y,s,t,157)
    shape(c,(231,388,275,390,411,451,438,403,459,447,272,497,231,388),K,117)
    blade(c,231,388,362,482,438,404,6,K,207)
    blade(c,250,406,264,463,360,432,19,W,99)
    blade(c,254,415,299,471,275,574,6,K,193)
    blade(c,231,386,216,360,196,352,2.2,K,186)
    blade(c,230,389,243,384,260,376,1.8,K,146)
    for x,y,s,t,a in ((186,302,1,-7,61),(721,545,1.22,-31,86),
                      (1197,321,1.28,18,18),(1030,427,.46,9,174),(153,507,.76,-33,143)):
        blade(c,x+18,598,x-27,y+49,x,y-2,5*s,K,222)
        _petals(c,x,y,s,t,a)
    blade(c,235,403,183,340,293,271,4,K,205)
    blade(c,289,271,307,274,341,275,2,K,207)
    _pad(c,328,277,.36,105,180)
    blade(c,1021,406,1056,333,1087,315,8,K,239)
    blade(c,1022,405,1050,310,1087,315,7,K,227)
    blade(c,794,535,893,440,944,449,8,K,105)
    wash(c,72,W,24)
    return _soft(surface,1.3)


def _soft(surface,radius):
    image=surface.makeImageSnapshot()
    px=np.frombuffer(image.bits(),np.uint8).reshape(image.height(),image.width(),4)
    cv.GaussianBlur(px,(0,0),radius,dst=px)
    return image


@lru_cache(3)
def _leaves(depth):
    """Two levels of focus behind the hand and a soft foreground lip."""
    layer=sk.Surface(1376,608)
    c=layer.getCanvas()
    c.translate(48,34)
    if depth<2:
        grad(c,[0xf8f6ef,W,W])
        for x,y,s,t in ((49,454,2.71,-48),(260,421,2.42,-16),(64,-22,3.3,152),(1374,168,2.85,-67)):
            _pad(c,x,y,s,t,115)
            blade(c,x+30,y+198,x-2,y-43,x,y,6)
        shape(c,(291,601,391,556,486,394,539,393,578,386,604,347,640,392,
                 691,433,722,523,809,591),K,44)
        mist(c,542,546,237,115,W,206)
        blade(c,157,332,268,447,338,313,35,K,93)
        blade(c,252,423,264,308,248,253,43,K,91)
        blade(c,83,560,146,362,77,348,26,K,175)
        spray(c,451,135,93,105,80,67,4,K,103)
        blade(c,363,540,421,261,392,240,5)
        _petals(c,390,280,1.96,14,127)
        blade(c,1220,412,1223,313,1104,230,3)
        _petals(c,1104,231,.89,-34,144)
        blade(c,510,476,582,439,645,455,19,K,149)
        blade(c,548,559,558,487,576,454,4,K,121)
        mist(c,307,287,576,375,W,58)
        spray(c,36,405,438,340,72,188,3)
    else:
        _pad(c,1136,499,3.32,-30,239)
        _pad(c,928,632,2.77,44,167)
        _pad(c,1124,480,2.28,41,213)
        _pad(c,1038,439,1.42,-12,207)
        blade(c,1016,468,1037,355,1084,345,33,K,154)
        blade(c,1050,440,1036,376,1092,353,27,K,172)
        blade(c,1074,399,1099,487,1179,491,5,W,142)
    return _soft(layer,(1.2,3.1,3)[depth])


@lru_cache(2)
def _lid(narrow):
    # A soft elliptical slit, held on twos at the cut.
    x,y=np.linspace(-1,1,640),np.linspace(-1,1,270)[:,None]
    if narrow:
        light=.36*np.exp(-2.72*x*x-13.7*(y-.02)**2)
    else:
        light=1-np.clip((np.abs(y)+.27*x*x-.29)/.82,0,1)
        light=light*light*(3-2*light)
    rgba=np.zeros((270,640,4),np.uint8)
    rgba[:,:,:3]=(3,1,4)
    rgba[:,:,3]=np.clip(255*(1-light),0,255)
    return sk.Image.fromarray(rgba,colorType=sk.kRGBA_8888_ColorType,
                              alphaType=sk.kUnpremul_AlphaType,copy=True)


def _wide(c,n):
    # Both drawings share one very slow push. All foot plants stay on the bank.
    zoom=1+.0008*(n-1502)
    with place(c,640,270,zoom):
        c.translate(-640,-270)
        c.drawImageRect(_hills(),sk.Rect.MakeXYWH(-48,-34,1376,608))
        for x,y,r in ((766,361,49),(845,334,63),(875,333,72)):
            mist(c,x,y,r,r,W,149)
        anchors=((766,399,28),(841,410,50),(882,405,24)) if n<1500 else (
            (783,420,33),(857,429,32),(904,433,29))
        for x,y,r in anchors:
            mist(c,x,y+1,1.4*r,7,K,36)
        discovery(c,n)
        if n<1500:
            mist(c,764,412,42,16,W,224)
            mist(c,881,417,48,21,W,255)
            mist(c,842,416,27,16,W,192)
        else:
            mist(c,778,433,56,25,W,254)
            mist(c,848,439,45,16,W,220)
            mist(c,907,447,65,17,W,207)
        for x,y,r in anchors:
            blade(c,x-r,y+2,x,y+4,x+r,y+3,4,W,248)
            blade(c,x-r,y,x,y-1,x+r*.71,y,1,K,56)
            blade(c,x-r*.9,y+6,x+8,y+6,x+r*1.5,y+5,1,K,26)


def _close(c,n):
    # As focus leaves the bloom the much closer sleeve stays in the sharp plane.
    t=n-1555
    with place(c,-48-.54*t,-34):
        c.drawImage(_leaves(0),0,0)
        focus=ease(n,1545,1562)
        if focus:
            c.drawImage(_leaves(1),0,0,ink=wet(K,255*focus))
    with place(c,774-.176*t,153-.183*t,1+.0008*t):
        c.translate(-774,-153)
        reaching(c)
    c.drawImage(_leaves(2),-48-.14*t,-34)


def draw(c,n):
    if n<1478:
        _river(c,n)
        return
    if n>=1574:
        sheet(c,K)
        return
    # Resolve the eyes before the change in posture. The two transition drawings
    # are soft, as are the first glimpses of the hand on the other side of the cut.
    blur=key(n,(1478,3.55),(1485,2.35),(1489,1.24),(1493,0))
    if n in (1500,1501):
        blur=1.66 if n==1500 else .92
    if 1529<=n<=1532:
        blur=2 if n<=1531 else .89
    scene=_wide if n<1529 else _close
    if blur>.24:
        layer=sk.Surface(1280,540)
        scene(layer.getCanvas(),n)
        c.drawImage(_soft(layer,blur),0,0)
    else:
        scene(c,n)
    if n<=1480 or 1526<=n<=1531 or n>=1569:
        c.drawImageRect(_lid(n==1478 or 1527<=n<=1530 or n>=1571),sk.Rect.MakeWH(1280,540))
