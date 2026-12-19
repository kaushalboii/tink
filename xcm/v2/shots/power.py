"""Nian's fall, cure, ruse and flight, keyed to the display-order exposure sheet."""
from math import cos, sin, pi
from random import Random

import cv2 as cv
import numpy as np

from xcm.engine import canvas as sk

from xcm.engine.brush import key, place, ease, box
from xcm.v2.characters.strokes import K, W, RED, GOLD, bloom, mark, oval, shape, hair, wash, mix
from xcm.v2.characters.nian import girl, beast, INK, FIRE
from xcm.v2.characters import pounce
from xcm.v2.characters.lion import streaming_mane
from xcm.v2.characters.portrait import IRIS_R, IRIS_X
from xcm.v2.characters.gesture import Reach
from xcm.v2.characters.turn import prayer_turn
from xcm.v2.characters.reverse import unravel
from xcm.v2.characters.figure import ascending
from .daybreak import finish as _finish
from .reed import loaded, mist, spray, wash as cloud
from xcm.v2.characters.care import kindness
from xcm.v2.characters.hamlet import activity
from . import pursuit
from xcm.v2.characters.retreat import retreat

SUN = 0xFFE4AE
ROSE = 0xFFBDAC
JADE = 0xB5F3EF
LILAC = 0xE0C9F8


def _spatter(c, x, y, r, rgb, a, seed):
    rng = Random(seed)
    bloom(c,x,y,r*1.25,rgb,a)
    for i in range(19):
        q = i*2.4
        d = rng.uniform(.36,1.14)
        spot = r*rng.uniform(.01,.21)*(1.21-d)
        oval(c,x+r*d*cos(q),y+r*d*sin(q),spot,spot*.88,rgb,a*.17)
        if i%3==0:
            bloom(c,x+r*d*cos(q),y+r*d*sin(q),max(1,spot*3),rgb,a*.37)


def _rake(c,amount,travel):
    # Diagonal ink, darkest through the core. Both reveals run between the streaks.
    with place(c,640+travel,243,1,-36):
        for j in range(6):
            h = j*126-301
            alpha=255*min(1,amount*2)
            width=(63+54*sin(j*4))*amount
            for i in range(7):
                dy=17*sin(4*j+i)
                start=h+dy
                hair(c,(892,start,467,start-52,-370,h-91+dy,-1251,h-82+dy*2),
                     0x040206,width*(2.75 if i==0 else .7),2,alpha if i==0 else .69*alpha)
                hair(c,(-859,h,23,h-68,456,start-37,1014,start),0x030104,width*1.21,2,alpha*.77)


def _fall(c,n):
    if n<1148:
        bloom(c,90,22,191,INK,128*ease((n-1135)/6))
        beast(c,638,263,1.12,t=n/30,openjaw=.03)
        for i in (-1,1):
            # Loose, fading flame outside each shoulder. Gold flecks climb
            # inside the blue wash while the shoulders hold their pose.
            for j in range(52):
                u=j/51
                x=640+i*(556+58*sin(13*u+.11*n+i))
                y=584-650*u
                r=13+18*sin(8*u+.12*n+i)**2
                bloom(c,x,y,r*1.7,FIRE,68)
                oval(c,x+9*sin(12*j),y,2+j%3,3,GOLD,147)
        if n>=1140:
            bloom(c,1037,481,621,K,199)
            if n>=1142:
                _rake(c,key(n,(1142,.24),(1143,.58),(1144,.61),(1145,1.02),(1147,1.31)),
                      key(n,(1142,673),(1143,343),(1145,62),(1147,0)))
        return
    if n in (1148,1149,1218,1219,1220):
        return
    if n<1218:
        washout=key(n,(1148,1),(1154,0))
        shade=key(n,(1151,0),(1196,.32),(1216,.78))
        box(c,0,0,1280,540,wash(0,134,842,281,mix(W,INK,shade),0x888589,0xE3DDE2))
        for j,(x,y,r) in enumerate([(428,340,338),(870,289,349),(1101,336,319),
                                   (350,156,242),(400,503,217)]):
            _spatter(c,x,y,r,INK,117+j%2*18+shade*98,j+827)
        # Light catches the edge of the wash as she falls across it.
        lift=1-ease((n-1179)/20)
        cloud(c,171,0x221F23,139,55-1.7*(n-1151),-156,1440,926)
        # A broken diagonal shore of pale paper against the tumbling brush.
        for side in (-1,1):
            with place(c,575,324,1,18,side<0):
                for j in range(26):
                    x=316+69*sin(j*3.89+side)+53*cos(j*.22+n*.049)
                    y=j*39-513+29*sin(j*2.83)
                    mist(c,x+91,y,199,117,W,146)
                    mist(c,x-59,y+13,114,26+22*sin(j),W,143)
                spray(c,92,317,9,48,251,210,9,K,126)
        for i in range(7):
            bloom(c,183+16*i,39+76*i,151,W,102*lift)
            hair(c,(178+12*i,56*i,183,33*i,326+11*i,127+48*i,363,184+i*57),W,
                 43+28*sin(i),2,28*lift)
        for j in range(6):
            bloom(c,907-60*j,105*j,141,W,120*lift)
        bloom(c,839,469,277,W,137*lift)
        pounce.tumble(c,n)
        cloud(c,66,0x514B51,159*ease((n-1183)/13),-70,-107,1392,871)
        if n>=1198:
            turn=ease((n-1198)/14)
            hair(c,(643,275,369,285,348,218-270*turn,748,-201),K,65,2,225*turn)
            spray(c,354,535,183,72,86,192,6,K,137*turn)
        box(c,0,0,1280,540,W,255*washout)
        box(c,0,0,1280,540,INK,shade*131)
        return

    # The dark canopy narrows into one falling stroke and then reverses polarity.
    if n>=1278:
        box(c,0,0,1280,540,0)
        for i in range(6):
            x=624+6*i
            hair(c,(x,0,x-5,143,x+8,372,x,716),W,13 if i else 5,2,216)
        return
    edge = key(n,(1221,-53),(1230,111),(1235,330),(1245,274),(1257,-325))
    for i in range(7):
        x=640+109*(i-3)
        _spatter(c,x,edge-286,329,0x565158,124,267+i)
    if n<1254:
        for j in (-1,1):
            with place(c,640,edge,1,flip=j<0):
                mark(c,"0 -661 L1024 -661 L984 -98 Q835 -347 533 -202 "
                     "C398 -102 143 -161 0 83Z")
                hair(c,(667,-281,380,-311,179,-222,0,140),INK,90,3,234)
                for k in range(21):
                    d=sin(k*4.1)*54
                    hair(c,(609+d,-287,359,-184+d,147+d,-167,19,63+d),
                         W if k%4==1 else K,13+k%7,2,91)
                    mist(c,151+12*k,-95+d,125,91,K,51)
    low=key(n,(1221,-7),(1231,93),(1237,1100),(1260,845),(1276,331))
    for i in (-1,1):
        hair(c,(640+15*i,-155,640+23*i,163,640+8*i,low*.57,640,low),K,62,3)
        for j in range(13):
            d=i*(16+9*sin(j*2.3+n*.074))
            hair(c,(640+d,-108,640+d*1.6,80,640+d,low*.64,640+d*.6,low),
                 K if j%5 else W,2+j%3,2,197 if j%5 else 43)
        for j in range(5):
            x=640+i*(124+j*99+54*sin(j*3.67+i))
            for k in range(12):
                u=k/11
                y=edge+u*(371+177*cos(j*2.5))
                y-=j*23
                mist(c,x+48*sin(j+i+u*6.8),y,54+13*sin(j),61,0x514E54,50*(1-u))
    if n<1225:
        return
    y=key(n,(1225,0),(1240,226),(1260,302),(1277,321))
    bloom(c,641,y,59,W,147)
    beast(c,641,y,.026,t=n/30,tilt=n*14)
    if n>=1261:
        box(c,0,0,1280,540,0xD3D1D1,50*ease((n-1261)/14))


def _reflection_village(c):
    box(c,-240,-113,1900,821,wash(0,-18,0,532,0xD8D2D0,W,0xC4BDBE,0xF2EEEE))
    for i,(x,y,s) in enumerate(((81,-79,1.57),(214,-62,1.52),(395,-58,1.53),
                               (619,-61,1.29),(1011,84,.51),(1172,142,.24))):
        pursuit.ridge(c,x,y,s,65+i)
        bloom(c,x+23,y+89,149,0x534D52,72)
    for i,(x,y,r) in enumerate(((44,230,1.39),(175,194,1.08),(565,301,.43),
                               (729,231,.76),(656,293,.86))):
        with place(c,x,y,r):
            shape(c,"-81 -15 L0 -63 L94 -23 L95 51 L-85 49Z",0xEEEAE9,1)
            mark(c,"-127 -9 L-57 -57 L17 -69 L107 -8 L36 -12 L-17 -51 L-64 -8Z",INK)
            mark(c,"-68 34 L-68 0 L-49 -1 L-49 34 M23 35 L23 3 L47 4 L47 41Z",0x727073)
            hair(c,(-65,0,-48,29,-55,54,-22,75),W,51,1,161)
        x-=64
        hair(c,(x,y+81,x+39,y+9,x-21,y-52,x-94,y-93),INK,9,2,171)
        for j in range(16):
            _spatter(c,x+67*sin(j*6.7)-36,y-61+38*cos(j*2),25,0xEF909F,91,j)
    for x,y in ((301,267),(356,282),(493,280)):
        hair(c,(x,y,x+5,y-77,x+15,y-8,x+36,y-92),INK,12,2,147)
        hair(c,(x,y-12,x-4,y-56,x-31,y-15,x-23,y-76),INK,5,2,185)
        for j in range(20):
            _spatter(c,x+47*sin(j*1.7),y-69+29*cos(j*2),17,0xEF738F,81,j)
    # Leave individual blossoms in the pink wash and let their stems break it.
    for x,y in ((86,74),(314,225),(385,212),(509,215),(644,229)):
        for j in range(17):
            u,v=x+57*sin(2.37*j),y+31*cos(1.7*j)
            hair(c,(x,y+46,x-7,y+25,u,v+17,u,v),INK,3,1,127)
            for k in range(5):
                oval(c,u+13*cos(5*k+j),v+12*sin(k*4),2+j%4,1.8+k*.39,0xDB566F,153)
    for j in range(12):
        y=224+8*j
        hair(c,(950,y,1287,y-7,1184,y+22,1573,y+3),INK,3+j%4,2,56)
    for j in range(9):
        x=268+54*j
        y=526-10*j-18*sin(.5*j)
        oval(c,x,y,41,9,INK,168)
        hair(c,(x-64,y+1,x-26,y-13,x,y+26,x+58,y),K,8,2,58)
    for j in range(8):
        x=24+191*j
        hair(c,(x-149,343,x,302,x+142,338,x+167,301),INK,28,2,79)
        hair(c,(x-78,433+37*sin(j),x+26,378,x+71,449,x+101,390),K,24,1,76)
    box(c,-149,-85,1770,766,0xDED6D2,49)


def _whorl(c,n):
    focus=ease((n-2065)/26)
    # The village drifts behind the iris as focus leaves the two figures.
    # Only this depth plane goes soft. The strokes reflected on the eye stay sharp.
    # At delivery keep the reflection at target resolution into the blur.
    scale=2 if c.image.width()>1280 else 1
    layer=sk.Surface(1280*scale,540*scale) if focus else None
    scene=layer.getCanvas() if layer else c
    if layer:
        scene.scale(scale,scale)
    travel=(n-2010)/70
    with place(scene,-203*travel,0):
        _reflection_village(scene)
        activity(scene,n)
        kindness(scene,n)
    if layer:
        image=layer.makeImageSnapshot()
        pixels=np.frombuffer(image.bits(),np.uint8).reshape(540*scale,1280*scale,4)
        cv.GaussianBlur(pixels,(0,0),scale*(2.7*focus+.12),dst=pixels)
        c.drawImageRect(image,sk.Rect.MakeWH(1280,540))
    box(c,0,0,1280,540,0x474249,51*ease((n-2043)/41))
    if n<2054:
        warmth=sin(pi*ease((n-2010)/38))
        for x,y in ((143,296),(230,309),(311,389),(449,342),(891,225),(793,315),(1053,326),(1247,320)):
            bloom(c,x-203*travel,y,146,SUN,182*warmth)
    if n>=2094:
        return
    for i in range(51):
        u=ease((n-2024-i%11)/32)
        a=(n-2006)*.074+i*2.4
        rise=ease((n-2024-i%7)/22)
        x=(1-u)*((145,312,463,780,909,1102,1254)[i%7]-203*travel+61*cos(4*i)) + u*(640+(380+115*cos(i))*cos(a))
        y=(1-u)*((309,380,370,320,243,345,377)[i%7]+93*sin(5*i)-290*rise) + u*(225+(255+59*cos(i))*sin(a))
        if n>2010+i%11*2:
            angle=57*a+84
            release=-33+360*round((57*((2052-2006)*.074+i*2.4)+117)/360)
            weight=rise*(1-ease((n-2052)/20))
            with place(c,x,y,(.44+.45*rise)*(.98+.32*cos(i)),angle+(release-angle)*weight):
                rgb=(SUN,0xFFE6A1,0xFFF6AF,0xFFF0A4)[i%4]
                bloom(c,0,0,67,rgb,140)
                hair(c,(18,0,-1,-11,-58,-9,-115,17),rgb,28,1,177)
                oval(c,12,-2,15,10,rgb,182)
                hair(c,(-20,-7,-34,-11,-62,-7,-88,6),W,5,2,139)
    if n>=2074:
        width = key(n,(2074,0),(2080,29),(2087,52),(2092,65))
        with place(c,641,232,1,(n-2074)*8):
            for j in range(4):
                d=7*sin(2*j)
                hair(c,(-444+d,127,-551+d,-232,-227,-382,172,-357),K,width,2,149)
                hair(c,(451+d,-127,535,257,182,421+d,-179,328),K,width,2,149)


# Each scale is exposed on twos or threes until the camera brakes on ones.
# Anchor the travelling pupil. The bridge passes through the same projection.
_PULLBACK = (
    (2094,618,248,41), (2096,618,252,28), (2099,610,257,19.9),
    (2101,607,257,14.55), (2103,603,257,10.45), (2106,601,257,7.79),
    (2109,597,258,5.42), (2111,596,258,3.56), (2114,593,259,2.65),
    (2115,592,259,2.1), (2116,590,260,1.67), (2117,589,260,1.36),
    (2118,588,260,1.16), (2120,588,260,1.05), (2121,588,260,1),
)


def _camera(n):
    _,x,y,s = next(row for row in reversed(_PULLBACK) if n>=row[0])
    return x+IRIS_X*s,y,s


def _reflection(c,n,x,y,s):
    with place(c,x-IRIS_X*s,y,IRIS_R*s/390):
        c.clipPath(sk.Path().addCircle(0,0,389),doAntiAlias=True)
        with place(c,-640,-226):
            _whorl(c,n)
        oval(c,0,0,395,395,0x8C8788,49+206*ease((n-2096)/12))
        fade = 1-ease((n-2100)/8)
        for j in range(26):
            a = 2.4*j + (n-2090)*.15
            r = 124+209*(j*17%26)/25
            with place(c,0,0,1,a*57.3):
                hair(c,(r,62,r+25,-28,r-18,-58,r-42,-100),
                     0xFFEA9E,28+15*sin(j),2,215*fade)
                hair(c,(r+8,47,r+25,-5,r-18,-68,r-42,-102),W,6,1,203*fade)
        with place(c,0,0,1,(n-2099)*22):
            for j in range(7):
                with place(c,0,0,1,j*57+3):
                    hair(c,(360,0,401,132,242,348,40,386),K,48-j*5,2)
            size = ease((n-2094)/3)
            oval(c,-43*(1-fade*.27),71*fade,123*size,134*size,K)
            hair(c,(26,4,-210,-213,-274,198,26,284),K,141*size,2)
            hair(c,(16,-7,-263,-211,-201,282,203,259),K,68*size,2,168)


def _reach(n):
    # Lead from the shoulder, then the elbow. The last joint to settle is the wrist.
    if n < 2270:
        shrug = key(n,(2175,0),(2186,.69),(2208,.85),(2212,.32),(2219,1),
                    (2242,1),(2245,.74),(2258,.74),(2260,0))
        x = key(n,(2178,-190),(2188,-145),(2194,-120),(2209,-124),(2214,-144),
                (2219,-148),(2242,-148),(2245,-169),(2258,-169),(2260,-221))
        y = key(n,(2178,449),(2187,282),(2194,252),(2208,250),(2214,385),
                (2216,356),(2219,223),(2242,223),(2245,187),(2258,187),(2259,428))
        ex = key(n,(2177,-222),(2186,-175),(2211,-168),(2218,-122),(2246,-183))
        roll = key(n,(2180,-15),(2192,5),(2209,4),(2215,-8),(2219,14),(2245,18))
        return Reach((x,y),(ex,401-59*shrug),roll,ease((n-2211)/8),shrug)
    # The hands rise beside the temples, descend and meet beneath the chin.
    inward = key(n,(2290,0),(2291,1))
    join = n >= 2304
    return Reach(((-302+180*inward)*(1-join),99+86*inward+80*join),
                 (-238+16*inward-42*join,339-57*join),(-16+26*inward)*(1-join),0,1,True,join)


def _healing_pose(c,n,x,y,s,dim):
    blink = key(n,(2162,0),(2163,1),(2183,1),(2184,0),(2258,0),(2259,1))
    nod = key(n,(2162,0),(2163,25),(2183,25),(2185,3),(2210,3),(2211,18),
              (2218,18),(2219,9),(2242,9),(2245,-12),(2258,-12),(2259,24),
              (2269,24),(2270,-13),(2290,-13),(2291,7),(2303,7),(2304,15))
    wind = key(n,(2223,0),(2226,.18),(2232,0),(2268,0),(2273,.04),
               (2290,.08),(2291,.41),(2303,.57))
    girl(c,x,y,s,t=n/30,scars=1-ease((n-2130)/19),blink=blink,nod=nod,
         pitch=nod/29,reach=_reach(n),wind=wind,shade=dim,
         prayer=n>=2270,smile=key(n,(2217,0),(2219,.76),(2244,1),(2258,1),(2259,0)),
         mouth=key(n,(2162,1),(2163,0),(2183,0),(2184,.92),(2209,.9),(2217,.44),
                   (2219,0),(2269,0),(2270,.68),(2301,.54),(2304,0)),
         gaze=key(n,(2182,0),(2184,-.23),(2208,-.22),(2219,-.13)),
         focus=key(n,(2181,0),(2184,.8),(2219,1)),
         look=key(n,(2182,0),(2184,1),(2217,1),(2245,.86)),
         brow=key(n,(2162,0),(2164,.2),(2184,0),(2214,-.23),(2219,.05),(2245,1)),
         yaw=key(n,(2310,0),(2311,.44)),tilt=key(n,(2310,0),(2311,7)))


def _gather(c,n,front):
    # Light travels in ellipses on either side of the picture plane.
    t=(n-2129)/30
    phase=(n-2130)*.076
    alpha=210*min(ease(t*1.86),ease((2219-n)/21))
    for i in range(20):
        a=i*2.4
        u=(i*.87+t*.75)%1
        if (u>.6)!=front:
            continue
        r=232+614*(u**2)
        x=640+cos(a+phase*.19)*r
        y=225+sin(a+phase*.19)*r*.55
        with place(c,x,y,.37+u**3*2.1,(a+phase*.19)*57.296):
            color=(SUN,ROSE,JADE)[i%3]
            oval(c,0,0,63,20,color,alpha*.62)
            bloom(c,0,0,64,color,alpha*.76)
    with place(c,637,383,1.12,-28):
        for j in range(2):
            c.save()
            c.scale(1 if j else -1,1)
            c.rotate(16*sin(phase))
            rr=1+.19*sin(phase*2)
            if front:
                hair(c,(-337,54,-333,312,350,105*rr,398,-66),0xFFBD75,22,3,alpha*.62)
                hair(c,(-298,91,-263,207,255,113*rr,352,33),0xFFEE8E,12,2,alpha*.76)
            else:
                hair(c,(-353,132,-565,-334,356,-189,426,82),GOLD,21,2,alpha*.62)
            c.restore()
    if not front:
        return
    power=key(n,(2141,0),(2166,1),(2218,.94),(2223,0))
    if power:
        # The hair catches a rim of light first. Keep the eye line clear.
        for i in range(21):
            a=i*.218+2.41
            x=638+210*cos(a)
            y=252+191*sin(a)
            rgb=(0xFFB6B3,0xFFE099,0xADFFF0)[min(2,(i+2)//8)]
            bloom(c,x,y,119,rgb,power*192)
            with place(c,x,y,1,a*57.3):
                hair(c,(59,-29,92,2,29,21,69,55),SUN,13,2,power*174)
                hair(c,(39,-17,66,2,32,15,78,43),rgb,27,2,power*121)
                bloom(c,55,12,52,SUN,power*125)
    # Follow the open hand, clear the fingertips, then sweep across the knuckles.
    power=key(n,(2162,0),(2175,.98),(2218,1),(2223,0))
    if power:
        cx=key(n,(2162,643),(2186,503),(2197,513),(2208,494),(2219,423))
        cy=key(n,(2162,626),(2185,399),(2194,315),(2209,325),(2216,477),(2219,346))
        for j in range(15):
            a=.36*j+n*.109
            x=cx+108*cos(a)
            y=cy+126*sin(a)
            clear=ease((n-2194)/10)*ease((2218-n)/6)
            alpha=power*(1-clear*ease((y-315)/78)*ease((x-348)/60)*ease((623-x)/51))
            bloom(c,x,y,115,GOLD,alpha*210)
            with place(c,x,y,.78+.18*sin(j),a*57.3):
                hair(c,(-3,-42,91,-72,58,27,-4,75),GOLD,33,2,alpha*168)
                hair(c,(-6,-38,74,-77,55,33,-8,87),SUN,6,2,alpha*145)
        for j in range(7):
            with place(c,cx+226*sin(5*j),cy+128*cos(j*4),.72,j*149+n*4):
                hair(c,(8,-41,-78,-17,-6,72,-60,54),GOLD,14,1,199*power)


def _impact(c,n):
    """Two ink accents. Rake across the cuff, then open away from the face."""
    rng=Random(213)
    with place(c,479,426,1,-3):
        for side in (-1,1):
            for _ in range(34):
                y=rng.uniform(-26,24)
                x=rng.uniform(29,124)
                hair(c,(side*911,y*2,side*508,y*.9,side*275,y,side*x,y*.74),
                     0x050407,rng.uniform(3,19),2)
    if n==2225:
        fans=[(449,415,-36,34),(566,191,-9,69),(677,148,17,83),
              (714,352,42,80),(737,411,72,27),(550,488,91,63)]
    else:
        fans=[(335,361,-48,81),(398,170,-19,43),(811,63,29,54),
              (978,212,43,73),(1039,318,67,65),(95,493,-72,62)]
    for x,y,angle,width in fans:
        with place(c,x,y,1,angle):
            for _ in range(43):
                w=rng.uniform(-width,width)
                v=rng.uniform(-153,46)
                length=rng.uniform(296,644)
                # Both ends fray. The first hit leaves daylight around the fan.
                hair(c,(w,v,1.2*w,-141,1.9*w,-278,2.5*w,-length),K,
                     rng.uniform(3,21),2)
                hair(c,(1.5*w,-156,1.1*w,-67,w,v-39,w*.72,v+23),K,
                     rng.uniform(4,19),2)


def _burst(c,n):
    """The crack gives way to broad curling petals, then clears from the centre."""
    phase=key(n,(2223,0),(2231,.2),(2245,.61),(2268,1),(2289,1.3))
    glow=key(n,(2223,.85),(2225,.77),(2227,.99),(2278,1),(2286,.18),(2290,0))
    sweep=key(n,(2223,0),(2226,0),(2233,1))
    bloom(c,640,278,702,SUN,glow*164)
    # Light expands into an unbroken field behind the hands, with darker corners.
    spread=ease((n-2226)/12)
    for side in (-1,1):
        bloom(c,640+257*side,227,456,ROSE if side>0 else SUN,glow*spread*163)
    for side in (-1,1):
        with place(c,640,396,flip=side<0):
            for j in range(6):
                a = j*17-8+phase*(9+j*3)+side*7
                with place(c,0,0,.82+.22*phase,a):
                    color=(ROSE,SUN,0xFFF49C,JADE,SUN,0xFFE2BA)[(j+side)%6]
                    rgb=wash(0,20,0,-608,SUN,color,0xFFD39F)
                    end=-557-127*cos(j*4+side+phase)
                    bend=(111+68*sin(j+phase*5))*sweep
                    width=(152+181*sweep)*(1+.26*sin(j*3+side))
                    hair(c,(0,27,-18,-321,-bend,-329,bend*.42,end),rgb,width,2,192*glow)
                    for k in range(5):
                        shift=sin(k*4.5)*width*.32
                        hair(c,(shift,0,shift-2*bend,-326,shift+bend*1.35,-333,
                                bend+shift*1.2,end+47*cos(k*4)),rgb,width*.27,2,148*glow)
                    hair(c,(32,-318,108-bend,-424,128+bend,-451,83+bend,end-69),
                         0xFFE6A5,18,2,156*glow)

    # The light turns inside out. Between the two held poses the last curls
    # of shade roll downstage, leaving a cool centre and warm outer edges.
    open_out=ease((n-2254)/8)
    if open_out:
        clear=ease((n-2275)/13)
        field=wash(18,196,1233,249,0xFFF4AC,0xFFF0B7,0xD7D1D1,0xFFDFCA,0xFFD6B0)
        mark(c,"-5 -5 L1285 -5 L1285 545 L-5 545Z",field,a=242*open_out*(1-clear))
        for side in (-1,1):
            with place(c,640,265,flip=side<0):
                bloom(c,354,88,305,0xB1FBF3 if side<0 else ROSE,98*open_out*(1-clear))
                for j in range(4):
                    spin=(n-2262)*.079+j*1.57+side*.64
                    y=303*sin(spin)
                    x=496+62*cos(spin)+214*ease((n-2272)/10)
                    with place(c,x,y):
                        rise=84*sin(spin*1.8+side)
                        ink=wash(-16,-91,61,111,0xA9A3AD,0x777079,0x90898E)
                        opacity=211*open_out*(1-clear)
                        for h in range(6):
                            d=sin(h*2.3+spin)
                            w=125 if not h else 32+21*d
                            hair(c,(274,32*d,137,-5+82*d,39,54+28*d,
                                    -34+43*d,rise+18*d),ink,w,2,opacity)
                        hair(c,(238,-82,184,116,25,98,-58,rise-24),ink,6,1,opacity)


def _cure(c,n):
    if n<2094:
        _whorl(c,n)
        return
    x,y,s = _camera(n)
    dim=key(n,(2129,0),(2155,.82),(2227,.84),(2269,.83),(2285,.18),(2293,.11))
    box(c,0,0,1280,540,mix(0xFBF9FC,0x38343B,dim))
    bloom(c,640,275,740,W,221)
    if 2129<n<2223:
        _gather(c,n,False)
    elif 2223<=n<2291:
        _burst(c,n)
    if n>=2304:
        prayer_turn(c,n)
    else:
        shadow=key(n,(2267,0),(2270,.98),(2279,.98),(2286,.44),(2290,.33),(2291,0))
        _healing_pose(c,n,x,y,s,max(dim,shadow))
        if 2130<=n<2223:
            box(c,0,0,1280,540,0x514D51,dim*28)
    if n<2109:
        _reflection(c,n,x,y,s)
    if 2129<n<2223:
        _gather(c,n,True)
    if n in (2225,2226):
        _impact(c,n)


def _change(c,n):
    if n<2355:
        box(c,0,0,1280,540,0xEAE8EA)
        bloom(c,657,280,658,W,218)
    if n<2322:
        prayer_turn(c,n)
        return
    if n<2332:
        unravel(c,n)
        return
    if n<2355:
        if n<2349:
            # The horns emerge on the original beats, with a little follow-through
            # in the outer brush ends and the hinge of the jaw.
            x,y,side,scale,angle=pounce._curve(n,
                (2332,278,360,-.51,1.22,-9),(2335,286,363,-.47,1.21,-12),
                (2336,396,393,-.18,1.48,-7),(2338,403,386,-.13,1.48,-7),
                (2339,786,219,.6,1.36,-6),(2341,790,217,.63,1.36,-7),
                (2342,951,230,1,1.08,4),(2344,955,228,1,1.08,3),
                (2345,998,190,1,1.12,-5),(2348,1009,177,1,1.12,-6))
            if not 2336<=n<=2338:
                with place(c,x,y,1,flip=n<2336):
                    if n<2336:
                        c.rotate(17)
                        c.scale(1,.49)
                    streaming_mane(c,n)
            beast(c,x,y,scale,t=n/30,full=False,tilt=angle,side=side,lift=.27,
                  quarter=2339<=n<2342,
                  openjaw=key(n,(2335,.02),(2338,.19),(2339,.8),(2342,.93),(2345,1)))
        else:
            pounce.rear(c,n)
        if n>=2346:
            pursuit.curtain(c,n)
        return
    pursuit.roar(c,n)


def _ruse(c,n):
    if n<2411:
        _change(c,n)
        return
    pursuit.road(c,n)
    if n<2520:
        return
    if n>=2535:
        size=key(n,(2535,2.22),(2538,1.82),(2544,1.04),(2555,.94),(2561,1.23),(2566,1.59))
        y=key(n,(2535,644),(2537,352),(2544,213),(2555,204),(2561,168),(2566,118))
        beast(c,639,y,size,t=n/30,openjaw=ease((n-2556)/6),
              lift=key(n,(2535,.92),(2547,.27),(2557,0),(2564,.72)))
        box(c,0,0,1280,540,0x201F24,49)
        if n>=2548:
            retreat(c,n)
        if n>=2563:
            for j in range(22):
                with place(c,645,251,1,j*16):
                    hair(c,(718,0,516,8,392,-4,240,0),W,31,4,49)
            # Sample the outward camera rush around the muzzle. The sleeve at
            # the edge travels farther during the exposure than the teeth.
            opening=key(n,(2563,0),(2566,.034),(2570,.048),(2575,.032),(2580,.021))
            if opening:
                field=c.image.copy()
                count=10 if field.width()==1280 else 19
                for j in range(1,count+1):
                    d=opening*j/count
                    rect=sk.Rect.MakeXYWH(-644*d,-244*d,1280*(1+d),540*(1+d))
                    c.drawImageRect(field,rect,ink=sk.Paint(Alphaf=1/(j+.38*count)))


    if n<2548:
        dust=key(n,(2518,0),(2524,.83),(2529,.64),(2538,.33),(2547,0))
        for j in range(25):
            x=641+(j-12)*(28+36*ease((n-2518)/12))
            y=457-283*abs(sin((j-12)*.19))*dust+74*cos(j*4.2)
            _spatter(c,x,y,91+76*dust,0xF2EFF0,dust*156,413+j)
        bloom(c,640,591,431,W,dust*211)


def _stream(c, start, end, tangent, tail, width, color, alpha=225):
    points=(*start,*tangent,*tail,*end)
    hair(c,points,color,width*1.49,0,alpha*.11)
    # The same brush runs along both the main spiral and the near corona.
    # Start light, load on the outside of the arc and run dry at the tip.
    knots=[]
    for i in range(35):
        u=i/34
        q=1-u
        weights=(q**3,3*q*q*u,3*q*u*u,u**3)
        x,y=(sum(v*w for v,w in zip(points[j::2],weights)) for j in (0,1))
        r=width*(.23+.36*sin(pi*u)**.7)*q**.41
        knots.append((x,y,r))
    loaded(c,knots,color,alpha,117,10)
    hair(c,points,0xFFF1CD,width*.29,1,alpha*.61)


def _orbit(c,n):
    t=n/30
    rng=Random(2244)
    box(c,0,0,1280,540,wash(150,21,94,617,0x302C2E,0x524F4E,0x989392))
    for j in range(13):
        y=439+107*sin(j+t*.4)
        bloom(c,rng.uniform(-70,1360),y,223,0xD4D1D0,86)
    if n<3079:
        for i in range(18):
            x=33*i
            y=448+(n-3066)*9+29*sin(i)
            bloom(c,x,y,78,ROSE,125)
            with place(c,x,y,.26):
                mark(c,"-128 10 L-52 -43 L89 -47 L146 6 L55 0 L59 60 L-51 59 L-52 5Z",INK)
    # Converging large ribbons narrow to fine coronas above her shoulders.
    cx=key(n,(3066,405),(3090,492),(3119,646),(3145,638))
    cy=key(n,(3066,432),(3087,382),(3118,294),(3153,269))
    u=ease((n-3108)/57)
    size=key(n,(3068,.94),(3117,.9),(3146,.52),(3172,.37))
    if n<=3129:
        # Three long, curving tips enter the empty sky before the orbit tightens.
        opacity=238*(1-ease((n-3110)/19))
        for i,(x,y,mid,tail,tip,w) in enumerate([
                (794,-141,(357,14),(62,579),(605,327),153),
                (1465,575,(922,-52),(66,179),(518,333),268),
                (-173,-208,(17,157),(153,211),(712,246),127),
                (647,722,(1053,353),(821,94),(472,351),128)]):
            w*=.43
            advance=min(1,max(0,(n-3066-i*3)/(18+i)))
            if advance<=0:
                continue
            swing=ease((n-3080)/33)
            tip=(tip[0]+135*swing,tip[1]-89*swing)
            tail=(tail[0]+78*swing,tail[1]+86*swing*sin(.19*n+i))
            start=(x,y)
            def blend(a,b):
                return tuple((1-advance)*f+advance*g for f,g in zip(a,b))
            a,b,d=blend(start,mid),blend(mid,tail),blend(tail,tip)
            m=blend(a,b)
            end=blend(m,blend(b,d))
            for j in (-1,0,1):
                knot=(m[0],m[1]+j*14*sin(n*.11+i))
                hair(c,(*start,*a,*knot,*end),SUN if j else 0xFFF3D4,
                     w if j==0 else w*1.18,3,opacity if j==0 else opacity*.41)
    for i in range(7):
        if n<3067+i*6:
            continue
        angle=key(n,(3066,0),(3110,13),(3152,137),(3184,275))
        mag=ease((n-3067-i*6)/23)
        with place(c,cx,cy,size,angle+i*54+17*cos(i)):
            h=201*cos(t*5+i*4)
            r=1475-561*u+156*sin(i*5)
            p=(r,376*sin(i+t*.67))
            e=(12+(1-mag)*r, -66-73*u)
            mid=(435+120*cos(i*1.7),-417+h)
            tail=(mag*57+(1-mag)*465,249+h)
            width=(57+22*sin(i))*(1-u*.74)
            # The outside end also comes to a point as the corona contracts.
            if n>=3120:
                _stream(c,p,(p[0]+210,p[1]-271),(p[0]+223,p[1]+113),
                        (p[0]+311,p[1]-134),width*2.3,GOLD)
            _stream(c,p,e,mid,tail,width,SUN if n<3104 else GOLD)
            for k in range(27):
                v=(k*.037+t*.45)%1
                q=1-v
                x=p[0]*q**3+3*mid[0]*v*q*q+3*tail[0]*v*v*q+e[0]*v**3
                y=p[1]*q**3+3*mid[1]*v*q*q+3*tail[1]*v*v*q+e[1]*v**3
                oval(c,x+23*sin(k),y+21*cos(k),rng.uniform(.6,2.8),1.35,SUN,rng.uniform(76,212))
    if n<3106:
        return
    power=ease((n-3106)/21)
    bloom(c,cx,cy,230,SUN,185*power)
    if n>=3122:
        ascending(c,n,cx,cy-55,.35+.07*u)
        bloom(c,cx,cy-55,78,LILAC,56)
    for i in range(6):
        a=t*3.5+i*1.07
        clear=ease((n-3131)/23)
        with place(c,cx,cy,.4+.62*power,(32-21*clear)*sin(a)):
            r=170+55*cos(a)
            h=67*sin(3*a)
            for j in (-1,1):
                # Part the near rings above and below the eyes at the crest.
                level = j*(122+36*clear)-7*clear
                _stream(c,(r,0),(-r,h),(r,level-34),(26-r,level+h),
                        31+16*cos(i),SUN if i%3 else ROSE,power*216)


def _radiant_pose(n):
    # Let the collar lead the dive. Keep the bridge over the neck as we push in.
    x=key(n,(3185,704),(3202,704),(3214,758),(3223,758),(3226,789),(3229,716))
    y=key(n,(3185,237),(3202,247),(3214,228),(3223,229),(3226,283),(3229,217))
    size=key(n,(3185,1.55),(3204,1.72),(3213,2.17),(3223,2.18),(3227,2.07),(3229,1.91))
    roll=key(n,(3185,2),(3204,3),(3214,7),(3223,7),(3227,10),(3229,11))
    return x,y,size,roll


def _radiance(c,n):
    t=n/30
    x,y,size,roll=_radiant_pose(n)
    box(c,0,0,1280,540,wash(0,0,165,580,0x80777A,W,0x79717C))
    girl(c,x,y,size,t=t,tilt=roll,glow=1,
         reach=_reach(2150),wind=.56,blink=1-ease((n-3204)/3),fierce=1,look=-.16,
         yaw=key(n,(3185,-.04),(3214,-.008),(3224,-.016),(3229,-.055)),
         launch=key(n,(3202,0),(3214,.25),(3222,.29),(3226,1),(3229,1.02)))
    for k in range(4):
        u=ease((n-3181-k*5)/6)
        if 0<u<1:
            a=sin(pi*u)
            with place(c,-372+2322*u,259,1,-14):
                bloom(c,0,0,538,GOLD,195*a)
                hair(c,(-537,0,-223,-237,255,239,827,0),SUN,434,1,215*a)


def draw(c,n):
    if n<1280:
        _fall(c,n)
    elif n<2315:
        _cure(c,n)
    elif n<2581:
        _ruse(c,n)
    elif n<3185:
        _orbit(c,n)
    elif n<3230:
        _radiance(c,n)
    else:
        _finish(c,n)
