"""The two dental arches, with individual crowns drawn from root to point."""
from math import atan2, cos, degrees, hypot, radians, sin
from typing import NamedTuple

from xcm.engine.brush import place
from .strokes import K, W, hair, mark, shape, wash


class Crown(NamedTuple):
    x: float
    y: float
    depth: float
    width: float
    length: float
    hook: float


def tooth(c, x, y, dx, dy, w, *, far=False, curl=0):
    """Light falls across curved enamel. The gum covers the top of each root."""
    length = hypot(dx, dy)
    with place(c, x, y, 1, degrees(atan2(-dx, dy))):
        # Both edges turn towards the tip. A soft plane takes the reflected
        # light from the tongue, leaving a narrow strip of paper on the ridge.
        r = w*.5
        a = curl*w
        end = .5*length
        path = (f"{-r} -3 Q0 -7 {r} -3 "
                f"Q{r*.91+a} {end} 0 {length} Q{-r*.71+a} {end} {-r} -3Z")
        if far:
            ivory = wash(-r,0,r,1,0x5D6471,0xC7D5D7,0xA6B3BA,0x6E7381)
        else:
            ivory = wash(-r,0,r,.16*r,0x687582,0xD6D6DB,W,0xEEECEE,0x7D8999)
        shape(c,path,ivory,min(2.4,w*.115),K)
        mark(c,f"{-r*.84} -2 Q0 -4 {r*.94} -2 L{r*.56+a*.4} {length*.22} "
             f"Q{a*.3} {length*.09} {-r*.62+a*.41} {length*.25}Z",0x484350,a=94)
        hair(c,(.71*r,0,.86*r+a,end*.7,.49*r+a*.5,end*1.44,0,length),
             K,w*.11,1,176)
        hair(c,(-r*.35,1,-r*.2+a,end*.77,a*.36,end*1.38,0,length*.85),
             W,w*.13,1,97 if far else 207)


def arch(yaw, lower, pitch=0):
    """Turn a horseshoe of roots around the vertical axis of the muzzle.

    The incisors alternate at the bite. Longer canines sit on the bend,
    with premolars receding behind them. Sort each arch from back to front.
    """
    roots = ((15,12,23,22),(43,39,24,24),(68,68,20,45),(99,87,16,21)) if lower else (
        (0,0,24,25),(27,28,24,28),(55,51,21,32),(79,68,22,48),(109,85,17,23))
    s, f = sin(radians(yaw)), cos(radians(yaw))
    row = []
    for angle,x,w,h in roots:
        for side in ((-1,1) if angle else (1,)):
            z = 68*cos(radians(angle))
            depth = z*f-x*side*s
            scale = 1+(depth-60)*.0022
            lateral = cos(radians(side*angle+yaw))
            row.append(Crown(x*side*f+z*s, -pitch*depth, depth,
                             w*scale*(.86+.14*abs(lateral)),h*scale,side))
    return sorted(row,key=lambda t:t.depth)


def bite(c, jaw):
    """The lips part at the corners first. The lower roots follow the chin."""
    y = 136+88*jaw
    shape(c,f"-97 57 Q-79 96 -81 {y-5} Q-78 {y+23} -58 {y+19} "
          f"Q-1 {y+9} 55 {y+20} Q81 {y+23} 80 {y-7} Q78 91 97 56Z",
          wash(-89,86,78,y,0x363841,0x777986,0xE6E3E1,0x666870),4)
    mark(c,f"-103 57 Q-74 115 -75 {y-4} Q-67 {y+10} -42 {y} "
         f"Q0 {y-10} 48 {y} Q74 {y+8} 76 {y-8} Q70 117 101 54Z")
    mark(c,f"-78 78 Q-48 {127+5*jaw} -68 {y-3} Q0 {y-9} 69 {y} "
         f"Q50 {118+8*jaw} 80 72Z",wash(0,80,0,y,0x28242D,0x4E5361,0xADC6CD))
    if jaw>.08:
        mark(c,"-5 98 C-18 134 -16 147 0 144 C22 144 12 121 6 98 "
             "Q5 121 0 123 Q-10 121 -5 98Z",K,a=212*jaw)
    crest = y-12-59*jaw
    mark(c,f"-63 {y} Q-61 {crest-9} -1 {crest} Q56 {crest-14} 64 {y} "
         f"Q0 {y-6} -63 {y}Z",wash(0,crest,0,y,0x829EAA,0xC9E4E7,0x738B9C))
    for lower in (True,False):
        for x,v,z,w,h,side in arch(0,lower):
            if abs(x)>78:
                continue
            base = y-4+.06*abs(x) if lower else 81+.025*abs(x)
            if lower and h>35:
                x += side*3
            height = h*(1 if h>37 else 1.22)
            tooth(c,x,base,-side*6,(-1 if lower else 1)*height,w+4,curl=.18*side)
    shape(c,f"-78 {y-8} Q-65 {y+4} -45 {y-5} Q0 {y-14} 47 {y-5} "
          f"Q71 {y+2} 77 {y-8} Q79 {y+24} 49 {y+16} "
          f"Q0 {y+7} -49 {y+16} Q-77 {y+23} -78 {y-8}",
          wash(0,y-10,0,y+17,0xD5D1D1,0x85838B,0x54565B),3)
