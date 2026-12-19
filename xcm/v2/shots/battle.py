"""The encampments, clash and duel, staged in increasingly tight planes."""
from random import Random
from math import sin, cos
from functools import lru_cache
from xcm.engine import canvas as sk

from .reed import (K, W, blade, ease, grad, line, mist, orb,
                   phase, loaded, spray, wash)

from xcm.engine.brush import place, key
from ..characters.clans import (PEARL, SHADOW, SILVER, EARTH, youth, elder,
                                folded, sleeve, high_pair, low_hand, splayed,
                                lifted, long_fingers, appeal,
                                rear_scout, rear_guard, young_herald, veteran,
                                raised_hand, crossed_hand, trailing_hand, escort_hand)
from ..characters.strokes import shape as ink, mark, oval, wash as tint, hair


RED, GREEN = 0x8e2830, 0x226b70


def _line_of_march(x, side):
    """The two columns bend around the pale hollow on different contours."""
    low = max(0, -x)
    return (-.17*x + (.42 if side == 1 else .16)*low
            + 7*sin(.034*x+side) + 12*sin(.017*x) + 4*cos(.091*x))


def _outrider(c, flag, tilt, step, high):
    # Small pools of light separate a head, a shoulder and the horse in the wash.
    with place(c, angle=tilt):
        hair(c, (4,4,17,12,23,9,39,24), K, 9, 2, 115)
        for leg in (-1,1):
            dx = 3.4*leg*step
            blade(c,-4,1,-7+dx,4,-6+dx,8,2.5,K,220)
            blade(c,6,-3,8-dx,2,7-dx,5,2.1,K,194)
        mark(c,"-10 -3 L-9 -8 L-8 -6 Q-3 -5 -3 -2 Q6 -10 9 -4 Q12 3 1 3 "
             "L-5 2 L-10 1 Q-12 -1 -10 -3Z", K, a=225)
        hair(c,(7,-4,13,-7,15,4,22,2),K,3,2)
        hair(c,(-8,-4,-5,-6,-4,0,-2,1),W,1.8,1,174)
        mark(c,"-4 -1 Q-6 -9 1 -10 Q6 -10 5 -2 L1 4 L-2 3Z",0x302E32)
        orb(c,-2,-11,2.5,2.8,K)
        hair(c,(-4,-12,-3,-14,1,-13,1,-11),W,1.6,1,203)
        hair(c,(-3,-8,-1,-8,0,-4,4,-4),0xD6CECA,2,1,164)
        hair(c,(0,-9,7,-8,8,-10,15,-7),flag,3,1,180)
        if high:
            with place(c,1,-3,1,12+11*step):
                line(c,[(0,5),(0,-24)],1.15,K,234)
                hair(c,(0,-21,8,-22,11,-13,23,-11),flag,8,2,240)
                hair(c,(0,-19,6,-14,13,-17,24,-7),flag,5,1,207)
                hair(c,(2,-21,5,-21,6,-18,12,-16),W,.95,1,195)


def _wick(board, seed, scale):
    """Break the painted edges at three scales. Keep the paper fixed in the layer."""
    import cv2 as cv
    import numpy as np

    image = board.makeImageSnapshot()
    h,w = image.height(), image.width()
    pixels = np.frombuffer(image.bits(),np.uint8).reshape(h,w,4)
    rng = np.random.default_rng(seed)
    # A narrow band at a time keeps the two maps smaller than the painting.
    knots = [(rng.standard_normal((h//cell+2,w//cell+2,2),dtype='f'),cell,amount)
             for cell,amount in ((40*scale,3.4),(9*scale,1.65),(3*scale,.73))]
    source = board.pixels()
    for y in range(0,h,128):
        end = min(y+128,h)
        xy = np.empty((end-y,w,2),'f')
        xy[:,:,0] = np.arange(w,dtype='f')
        xy[:,:,1] = np.arange(y,end,dtype='f')[:,None]
        warp = xy.copy()
        for values,cell,amount in knots:
            warp += cv.remap(values,xy/cell,None,cv.INTER_CUBIC)*(amount*scale)
        cv.remap(source,warp,None,cv.INTER_LINEAR,dst=pixels[y:end],
                 borderMode=cv.BORDER_REPLICATE)
    return image


@lru_cache(4)
def _armies(side, scale):
    """Build a broken ink silhouette for each advancing flank."""
    board = sk.Surface(1580*scale,720*scale)
    c = board.getCanvas()
    c.scale(scale,scale)
    c.translate(795,234)
    rng = Random(416+side)
    flag = RED if side>0 else GREEN
    # Pools of diluted ink trail the groups. Leave breaks between the companies.
    for j in range(83):
        x = rng.gauss(28,240)
        y = _line_of_march(x,side)+rng.uniform(36,145)
        mist(c,x,y,rng.uniform(49,191),rng.uniform(24,79),K,rng.randint(29,89))
    for j in range(49):
        x = rng.gauss(12,237)
        y = _line_of_march(x,side)+rng.uniform(0,56)
        dx = 155+.22*x
        dy = rng.uniform(69,225)
        for k in range(11):
            u,v = x+rng.gauss(0,28),y+rng.gauss(0,12)
            w = rng.uniform(4,68)
            hair(c,(u,v,u+.29*dx,v+.32*dy,u+dx,v+.93*dy,
                    u+1.35*dx,v+1.37*dy), W if k in (4,9) else K,w,2,
                 rng.randint(9,35))
    # Wet dabs for the ranks. Smaller silhouettes dissolve into the wake.
    for j in range(138):
        x = rng.gauss(32,272)
        y = _line_of_march(x,side)+rng.expovariate(1/64)
        size = rng.uniform(.52,1.22)
        for k in range(11):
            u,v = x+rng.gauss(0,14),y+rng.gauss(0,12)
            length = rng.uniform(13,76)
            color = K if k%5 else W
            hair(c,(u,v,u+8,v+10,u+length*.5,v+length*.41,
                    u+length,v+length*.76),color,size*rng.uniform(4,22),2,rng.randint(45,173))
            orb(c,u-2,v-3,size*2.7,size*3.5,color,154)
            if k==3:
                hair(c,(u,v,u+6,v+7,u+6,v+17,u+18,v+23),flag,6,1,167)
        spray(c,j+121,x,y,24,16,32,3.5,K if j%3 else W,174)
    for j in range(40):
        x = rng.gauss(0,229)
        y = _line_of_march(x,side)+rng.uniform(48,193)
        hair(c,(x,y,x+26,y+14,x+46,y+25,x+107,y+75),W,19,2,91)
        spray(c,j+73,x,y,32,21,71,5,W,138)
    for j in range(44):
        x = rng.uniform(-549,579)
        depth = rng.uniform(51,249)
        y = _line_of_march(x,side)+depth
        mist(c,x,y,143,81,0xD9D6D6,rng.randint(14,87))
    # Wind tears the leading bands apart, leaving pale ribbons of bare ground.
    for j in range(28):
        x = rng.gauss(4,293)
        y = _line_of_march(x,side)+rng.uniform(2,95)
        for k in range(11):
            u,v = x+rng.gauss(0,20),y+rng.gauss(0,18)
            hair(c,(u,v,u+19,v+11,u+29,v+14,u+63,v+53),K if k%4 else W,
                 rng.uniform(6,20),2,rng.randint(56,170))
            spray(c,113*j+k,u,v,17,13,16,4,W if k%2 else K,151)
    for j in range(7 if side>0 else 3):
        x = rng.gauss(26,195)
        y = _line_of_march(x,side)+rng.uniform(75,148)
        loaded(c,[(x+i*4,y+2.9*i+3*sin(.37*i),max(.4,4.5-i*.14))
                  for i in range(31)],K,rng.randint(85,175),j+71,3)
        spray(c,j+151,x,y,30,19,23,2.5,W,199)
    return _wick(board,315+side,scale)


def _leaders(c,side,n):
    rng = Random(261+side)
    flag = 0xB52B36 if side>0 else 0x096F73
    # Unequal intervals and staggered gallops keep the forward silhouettes distinct.
    for row in (2,1,0):
        for j in range(46):
            x = (j-23)*12.7+4.8*row+rng.uniform(-7,7)
            t = (n-510)*.45+rng.random()*6
            y = _line_of_march(x,side)+rng.uniform(-9,8)+row*21+14*sin(.031*x+1.1*row)
            z = rng.uniform(.58,1.38)*(1-.39*abs(x)/295)
            with place(c,x+2.6*cos(t),y+1.5*sin(t),side*z,flip=side<0):
                _outrider(c,flag,rng.uniform(-18,11),sin(t),not (j+2*row)%11)
    for j in range(4):
        x = (-83,-36,-9,60)[j] if side>0 else 39*j-21
        y = _line_of_march(x,side)
        with place(c,x,y,side*(1.23+.13*sin(2*j)),-8+4*sin(n*.42+j),side<0):
            _outrider(c,flag,0,sin(n*.38+j),True)
            if side<0:
                hair(c,(3,-21,9,-32,30+7*j,-43,51+9*j,-74-11*sin(.18*n+j)),flag,6,2,204)
    for j in range(11):
        x = rng.uniform(-368,334)
        y = _line_of_march(x,side)+rng.uniform(36,123)
        mist(c,x,y,74,32,W,95)
    for j in range(52):
        x = rng.uniform(-398,395)
        y = _line_of_march(x,side)+rng.uniform(-7,120)
        spray(c,48+j,x,y,28,21,17,3.6,K if j%2 else W,162)


def _falling_leaf(c,x,y,s,angle,a):
    with place(c,x,y,s,angle):
        loaded(c,[(-121+5*i,-12*sin(i*.134),32*sin(i*.0654)**1.28)
                  for i in range(49)],K,a,66,13)


def _stampede(c, n):
    scale = 1 if c.image.width()<=1280 else 2
    air = sk.Surface(1280*scale,540*scale)
    field = air.getCanvas()
    field.scale(scale,scale)
    grad(field,[0xA29E9F,0xBFBABC,0x9C9998])
    mist(field,709,232,481,152,0x514D50,187)
    wash(field,89,K,54)
    wash(field,326,W,83)
    camera = key(n,(510,.72),(518,.83),(528,.93),(546,1),(557,1.021))
    gap = key(n,(510,154),(518,66),(528,42),(539,34),(547,24),(557,19))
    for side in (-1,1):
        with place(field,666+side*(gap*.53-4),253+side*gap,side*camera):
            field.drawImageRect(_armies(side,scale),sk.Rect.MakeXYWH(-795,-234,1580,720))
            _leaders(field,side,n)
    # The camera finds the centre first. Broad strokes in the corners keep rushing by.
    rng = Random(938)
    for j in range(231):
        x,y = rng.gauss(650,253),rng.gauss(262,157)
        dot = rng.uniform(.4,2.6)
        orb(field,x,y,dot,dot,K if j%3 else W,rng.randint(86,232))
    for x,y in ((0,45),(30,480),(1280,250),(980,-70),(1081,551)):
        mist(field,x,y,444,291,0xACA8A8,154)
    for x,y,r in ((85,25,401),(1124,490,247),(1208,48,274),(653,250,118)):
        mist(field,x,y,r*1.42,r,K,58)
    wash(field,27,0xC6C3C3,71)
    view = air.makeImageSnapshot()
    rush = key(n,(510,.245),(520,.119),(531,.076),(540,.060),(549,.042),(557,.029))
    count = 8+round(62*rush)
    for j in range(count):
        delta = rush*j/count
        c.drawImageRect(view,sk.Rect.MakeXYWH(-659*delta,-245*delta,
                        1280*(1+delta),540*(1+delta)),ink=sk.Paint(Alphaf=1/(1+j)))
    strength = 1-ease(n,510,539)
    for x,y,w,h in ((0,40,512,405),(1280,130,525,473),(115,540,581,283),
                     (1061,564,509,227),(765,-85,394,241)):
        mist(c,x,y,w,h,W,26+229*strength)
    wash(c,9,W,53+131*strength,-231-3*(n-510),-170)
    wash(c,71,W,199*(1-ease(n,509,520)))
    for j in range(15):
        x,y = rng.uniform(240,888),rng.uniform(140,401)
        spray(c,67+j,x,y,57,31,14,3.5,K if j%3 else W,119*(1-strength))
    _gust(c,n)


def _gust(c,n):
    if n<522:
        t = n-510
        drift = 1-ease(n,511,521)
        _falling_leaf(c,429-38*t,54+4*t,1.33-.045*t,13+2.9*t,144*ease(n,503,509)*drift)
        _falling_leaf(c,689-24*t,357-31*t,1.08-.022*t,50-22*sin(.53*t),150*ease(n,502,509)*drift)
    if n<530:
        t = n-510
        _falling_leaf(c,1046-32*t,459-15*t,1.19-.036*t,15+95*ease(n,516,524),
                      118*ease(n,505,509)*(1-ease(n,512,522)))


def _rider(c, x, y, s, n, side, seed):
    col = RED if side > 0 else GREEN
    t = .13*n+seed*4
    with place(c, x, y+5*sin(2*t)*s, s, -3+4*sin(t), side < 0):
        hair(c,(-163,38,-79,33,-15,56,70,38),K,18,2,99)
        for j in range(4):
            a = 21 if j<2 else -27
            stride = 1.7*t+(0,.93,3.3,4.2)[j]
            knee = a+16*cos(stride)+(4 if j<2 else -7)
            lift = 12+11*sin(stride)
            foot = knee+19*cos(stride-.67)
            heel = 45-lift*.64-5*sin(stride*.8)
            opacity = 205 if j%2 else 137
            hair(c,(a,-4,a,8,knee,11,knee,21),K,12,2,opacity)
            hair(c,(knee,19,knee,25,foot,heel-8,foot,heel),K,4,1,opacity)
            line(c, [(foot,heel-4), (foot+3,heel)], 4.3, K, opacity)
        ink(c, '-37 -14 Q-14 -10 9 -18 C20 -36 32 -40 36 -49 L39 -41 L48 -44 '
            'L46 -39 Q69 -22 65 -19 Q62 -16 46 -21 Q41 -23 37 -12 '
            'Q30 24 -20 10 C-63 15 -61 -1 -74 4 Q-58 -23 -42 -2Z', K, 0, a=176)
        hair(c, (30, -40, 38, -21, 21, -14, 14, -16), 0xaca5a8, 24, 2, 140)
        for j in range(6):
            hair(c, (42, -41+j, 25, -47+j*3, 12, -31, 2+j, -38+j), K, 2, 1, 182)
        hair(c, (-39, -8, -69, -24, -68, 16, -81, 0), K, 11, 2, 148)
        if s > .68:
            hair(c,(45,-38,49,-29,56,-27,64,-21),SILVER,4,1,114)
            hair(c,(38,-35,40,-33,50,-35,50,-28),K,5,1)
            oval(c,46,-34,1.2,.7,PEARL,159)
            hair(c,(12,4,24,0,32,-31,35,-26),W,5,1,92)
            hair(c,(-20,12,-48,13,-51,-25,-20,-12),K,11,2,142)
            hair(c,(-37,-10,-63,-31,-66,3,-83,-18+6*sin(t)),K,4,2,144)
            hair(c,(-24,4,-82,23,-93,11,-127,26),K,19,2,75)
        with place(c,-13,-12,1,6*sin(t)+(5 if seed%2 else -11)):
            ink(c,'-9 8 Q-8 -18 9 -27 L22 -24 L17 -4 L29 5Z',
                tint(-3,-26,24,-13,K,SHADOW,K),0,a=226)
            hair(c,(16,-26,1,-30,-6,-3,-43,-12+6*sin(t)),K,16,2,205)
            mark(c,'-1 -1 Q5 -14 14 -8 L9 11 L16 15 L3 14 L2 5Z', K)
            orb(c,19,-31,7,8)
            hair(c,(22,-36,21,-53,7,-26,-12,-45+3*sin(t)),K,4,1)
            if s > .65:
                mark(c,'18 -33 Q23 -36 25 -32 L24 -27 L20 -27Z',PEARL,a=129)
                hair(c,(12,-17,1,-18,7,-26,18,-25),PEARL,4,1,122)
                hair(c,(4,-7,13,-16,18,-9,8,5),SILVER,3,2,162)
            if seed%3:
                line(c,[(14,-21),(19,-11),(33,-18)],3.5)
                oval(c,33,-18,3.2,2.7,K)
            else:
                line(c,[(14,-22),(28,-13),(34,-11)],3.8)
                hair(c,(31,-11,48,1,58,-23,75,-14),K,1.9)
        if seed % 3 != 0:
            alpha = 4*sin(n*.17+seed)
            with place(c, 0, -33, 1, alpha-8):
                line(c, [(-6,0), (95,-77)], 2.3)
                hair(c, (75,-62, 40,-65, 36,-38, -18,-49+alpha), col, 17, 2, 238)
                hair(c, (68,-61, 33,-39, 41,-63, -26,-35-alpha), col, 7, 1, 193)
                hair(c, (62,-60, 29,-54, 28,-70+alpha, 8,-61), col, 4, 2, 180)
        hair(c, (26,29, -68,36, -66,61, -134,50), K, 20, 2, 78)


def _shutter(c, draw, n, blur):
    """Expose one moving plane. Average its premultiplied colours and coverage."""
    import cv2 as cv
    import numpy as np

    scale = 1 if c.image.width() <= 1280 else 2
    board = sk.Surface(1280*scale,540*scale)
    plane = board.getCanvas()
    plane.scale(scale,scale)
    draw(plane,n)
    frame = board.makeImageSnapshot()
    dst = np.frombuffer(frame.bits(),np.uint8).reshape(540*scale,1280*scale,4)
    cv.blur(board.pixels(),(2*round(scale*blur/2)+1,2*scale+1),dst=dst)
    c.drawImageRect(frame,sk.Rect.MakeXYWH(0,0,1280,540))


def _horsemen(c, n):
    grad(c, [0x827e80, 0xcfcacd, 0x454145])
    for i in range(19):
        x = i*105-286
        hair(c, (x,-120, x+32,58, (x+640)*.5,118, 640,270), K, 97, 2, 24)
    mist(c, 634, 274, 657, 299, W, 207)
    rng = Random(482)
    for j in range(29):
        x,y = rng.uniform(-168,1169),rng.uniform(303,521)
        mist(c,x,y,rng.uniform(81,353),rng.uniform(9,37),W if j%3 else K,119)
    for j in range(11):
        x = 119*j-58
        hair(c,(x,553,x-32,346,511+53*j,378,641,298),SHADOW,76,2,48)
        hair(c,(x,271,x+40,299,x+312,280,x+545,299),K,12,2,60)
    wash(c, 66, K, 76, -208,350,1734,362)
    for sign,color in ((1, RED), (-1, GREEN)):
        with place(c, 0 if sign>0 else 1280, 0, 1, 0, sign<0):
            for j in range(2):
                with place(c, 39+j*156, 77+j*51, 1-.45*j, 3*sin(j+n*.11)):
                    line(c, [(-126,170),(358,-101)],5,K,205)
                    hair(c, (286,-58,214,-40,214,55,-9,51),color,38,2)
                    hair(c, (254,-42,95,14,112,-16,-45,78),color,10,2,176)
                    hair(c, (208,-24,96,32,91,-26,-45,-42),color,9,2,166)
    for sign in (1,-1):
        for j in range(24):
            u = 648-sign*(16+17*j)
            v = 263-5*sin(9*j)+.71*j
            hair(c,(u,v,u-9,v-3,u+3,v-16,u-22*sign,v-12-1.1*j),K,8+.42*j,1,96)
            hair(c,(u,v,u+14*sign,v-30,u+18*sign,v-18,u+sign*(15+21*sin(j)),v-37-12*cos(j*8)),K,1.9,1,91)
        for j in range(13):
            p = (j+.45)/12
            advance = 83*ease(n,551,586)*p*p
            crowd = (1+.21*sin(5*j+sign))*(.95+.04*sign)
            _rider(c, 635-sign*(43+733*p*p-52*sin(j*18+sign)-advance),
                   267+87*p*p+26*cos(j*27+sign), (.17+2.16*p*p)*crowd, n, sign, j+sign)
    wash(c, 75, 0x736A6B, 62)
    wash(c, 6, W, 64, -249, 257, 1770, 202)
    spray(c, 22, 668, 351, 392, 50, 346, 4, W, 197)
    mist(c, 650, 310, 655, 131, W, 91)
    mist(c, 640, 315, 446, 144, W, 119)
    for i in range(8):
        x = 212*i-89
        y = 354+27*cos(i*13)
        hair(c,(x,y,x+57,y+34,x+68,y-22,x+210,y+5),W,36,2,91)
        spray(c,190+i,x,y,81,19,42,3.5,W,122)
    if n >= 560:
        for sign in (1, -1):
            _rider(c, 644-sign*(928-177*ease(n, 558, 576)),
                   366, 3.16, n, sign, 3)


def _far_pair(c, n):
    back = 1-ease(n, 571, 577)
    with place(c, -365*back+20*ease(n,584,599), 34*back):
        ink(c, '84 572 Q179 541 274 429 Q352 341 392 266 L548 282 '
            'Q541 355 477 381 L451 443 Q421 538 527 563 L378 572 '
            'Q335 522 313 510 Q258 529 211 576Z',
            tint(296,417,444,279, 0x847e80, PEARL, SHADOW, W), 5)
        hair(c, (307,368, 381,433, 407,434, 474,452), K, 18, 2)
        hair(c, (361,326, 404,365, 481,377, 497,417), K, 8, 2)
        hair(c, (372,431, 274,421, 270,535, 150,535), K, 7, 1)
        hair(c, (430,286, 377,387, 338,365, 128,338), K, 26, 2, 150)
        rear_scout(c)
        ink(c,'391 269 Q424 222 488 246 Q518 286 467 337 '
            'Q441 354 433 307 L388 303Z',tint(425,240,482,302,SHADOW,PEARL,W,SILVER),3.5)
        hair(c,(469,331,485,321,509,262,484,246),K,7,1)
        ink(c,'340 288 Q377 225 421 253 Q469 235 461 302 '
            'Q452 357 398 315 L350 317Z',tint(397,247,382,311,0xb59c9e,EARTH,SHADOW,K),3.5)
        ink(c,'328 279 L358 246 Q401 248 391 268 Q381 295 372 298Z',
            tint(374,254,353,286,W,0xa89da1),2.6)
        hair(c,(367,249,393,242,391,305,355,308),K,4,1)
        hair(c,(413,252,401,246,409,282,440,265),K,7,2)
        ink(c, '-75 -5 L285 213 L259 259 L-96 24Z', PEARL, 5)
        line(c, [(245,271),(291,201)], 17, K)
        line(c, [(268,234),(319,262)], 16, K)
        escort_hand(c)
    with place(c, 320*back, 14*back):
        ink(c, '826 214 Q970 260 881 379 L1024 560 L660 565 '
            'Q729 502 762 362 L775 264Z', tint(782,400,907,442, 0x514e53, SILVER, SHADOW), 5)
        hair(c, (807,397, 843,483, 921,437, 936,510), K, 9, 2)
        hair(c, (835,368, 809,388, 885,389, 914,423), K, 10, 1)
        sleeve(c, (880, 295), (873, 341), (791, 308), 83, SILVER)
        rear_guard(c)
        hair(c,(802,189,769,129,859,195,894,141-14*sin(.36*n)),K,19,2)
        mark(c,'796 177 Q789 162 796 159 Q808 150 805 179', K,3)
        hair(c,(787,257,866,247,857,327,834,333),K,4,1)
        hair(c,(802,363,827,351,884,416,886,329),K,6,2)
        with place(c, 716, 326, 1, -13):
            oval(c, 0, 0, 90, 152, K)
            oval(c, -7, 0, 85, 143, tint(-77,-110,89,28, SHADOW, PEARL, SILVER))
            for size in (33, 42, 68):
                oval(c, -18, 0, size, size*1.7, K, 209, 3)
            for i in range(10):
                x,y = -6+77*cos(i*.628), 132*sin(i*.628)
                oval(c, x, y, 6, 8, SHADOW)
                oval(c, x-2, y-3, 3, 3.5, PEARL)
    if n >= 576:
        hair(c, (670,267, 798,372, 559,506, 40,490), W, 52, 2, 209)
        hair(c, (656,262, 839,385, 519,509, 45,490), W, 21, 2)
        _flares(c, 707, 323, 1.8*(n-575), 1.2)


def _middle_pair(c, n):
    d = key(n, (584,447), (586,202), (588,144), (593,60), (599,0), (603,-10))
    for side in (1,-1):
        with place(c, -side*d, 23*sin(d/200)):
            with place(c, 0 if side == 1 else 1250, 0, 1, 0, side == -1):
                col = EARTH if side==1 else SILVER
                ink(c, '-74 281 Q22 98 268 234 Q385 197 355 333 '
                    'L223 478 L444 620 L-110 618Z',
                    tint(133, 151, 230, 464, SHADOW, W, col, SHADOW), 6)
                hair(c, (-23,360, 121,461, 240,451, 275,402), K, 12, 2)
                ink(c, '-68 192 Q49 117 140 194 Q169 293 80 319 '
                    'Q46 283 -59 299Z', tint(20,143,99,297, SHADOW, col, K), 4)
                for j in range(3):
                    hair(c, (-65,213+j*20, 33,158+j*14, 84,228+j*15, 120,210+j*24), K, 6, 2)
                if side > 0:
                    ink(c,'233 293 Q282 224 325 324 L358 387 Q322 474 263 444 '
                        'Q226 405 233 293Z',tint(240,320,350,343,SHADOW,EARTH,0xb49896,K),4)
                    ink(c,'229 351 C228 217 333 222 334 319 Q291 302 229 351Z',
                        tint(242,314,309,276,K,SHADOW,PEARL),3.6)
                    ink(c,'287 363 C322 399 344 347 376 330 L409 359 '
                        'Q397 437 319 449 Q269 458 278 407Z',
                        tint(319,348,371,413,PEARL,EARTH,SHADOW,K),3.8)
                    ink(c,'312 369 L369 327 Q380 351 412 356 L373 411 Q331 413 312 369Z',
                        tint(340,354,386,396,SHADOW,PEARL,W,0x7e747d),3)
                    hair(c,(324,391,315,408,378,445,396,368),K,7,2)
                    with place(c, 238, 187, 1, 8-5*ease(n,586,598)):
                        young_herald(c)
                else:
                    ink(c,'247 258 Q316 230 345 315 L432 312 L454 386 '
                        'Q332 459 276 412 Q219 368 247 258Z',
                        tint(358,251,288,426,SILVER,0x727278,SHADOW,K),4.5)
                    ink(c,'286 233 Q393 232 401 323 Q341 376 294 336 Q326 294 286 233Z',
                        tint(306,253,370,349,PEARL,SILVER,K),3.7)
                    hair(c,(388,333,325,370,350,245,289,237),K,8,2)
                    ink(c,'384 384 L515 343 L538 287 L444 299 Q365 275 384 384Z',
                        tint(446,295,451,358,SILVER,PEARL,W,SHADOW),3.7)
                    hair(c,(541,342,461,345,404,404,367,392),K,8,1)
                    oval(c,152,335,58,46,tint(126,297,204,373,SILVER,W,SHADOW))
                    hair(c,(207,328,197,384,142,385,101,373),K,9,2)
                    hair(c,(71,241,123,288,174,138,225,263),SHADOW,4,1)
                    ink(c,'-38 388 Q38 336 84 382 L66 443 L-24 458Z',
                        tint(58,370,82,415,PEARL,SHADOW),3.2)
                    with place(c, 249, 183, 1, 6, True):
                        hair(c,(4,-80,-15,-173,94,-62,148,-119+12*sin(n*.22)),K,28,2)
                        hair(c,(6,-80,-36,-157,86,-68,114,-110+15*sin(.2*n)),SHADOW,11,2)
                        veteran(c)
            if side > 0:
                ink(c, '-125 483 Q376 333 840 76 L1088 -79 L913 79 L836 98 '
                    'Q401 339 -118 507Z', tint(345,325,388,365, PEARL, SHADOW), 5)
                hair(c, (840,80, 787,58, 736,132, 643,78), RED, 33, 2)
                raised_hand(c)
            else:
                ink(c, '163 -54 Q257 81 462 197 Q852 361 1352 462 L1351 484 '
                    'Q1071 448 460 212 Q264 189 163 -54Z', PEARL, 4)
                line(c, [(456,232),(490,167)], 16)
                crossed_hand(c)
                trailing_hand(c)
    if n >= 588:
        _flares(c, 541, 243, n-587, 1.35)


def _meeting(c, n):
    _shutter(c,_horsemen,min(n,583),11-5*ease(n,565,585))
    if n >= 571:
        if n < 582:
            _shutter(c,_far_pair,n,18-14*ease(n,575,582))
        else:
            _far_pair(c,n)
    if n >= 584:
        _shutter(c,_middle_pair,n,16-13*ease(n,590,607))
    wash(c, 33, 0x292329, 61+46*ease(n,599,604))
    if n >= 603:
        if n < 614:
            _shutter(c,_lock,n,19-14*ease(n,606,614))
        else:
            _lock(c,n)



def _mailed(c, x, y, s=1, angle=0):
    with place(c, x, y, s, angle):
        for j in range(5):
            for i in range(4-j//2):
                with place(c, i*28+10*(j%2), j*16):
                    hair(c, (1, 0, 6, 18, 22, 23, 31, 1), SHADOW, 3, 1, 215)
                    hair(c, (8, 12, 12, 17, 24, 15, 27, 10), W, 2, 1, 115)


def _white_body(c):
    ink(c, '-53 467 Q25 255 279 240 Q418 245 466 442 L393 620 L-40 673Z',
        tint(60, 536, 280, 295, SHADOW, 0x93888d, W), 5)
    ink(c, '74 310 Q154 217 266 308 Q345 319 337 418 Q281 464 231 515 '
        'Q89 464 74 310Z', tint(148, 483, 191, 336, SHADOW, PEARL, W), 4)
    _mailed(c, 128, 343, 1.35, 13)
    ink(c, '221 232 C165 244 59 284 -71 387 Q107 438 251 426 '
        'Q323 432 449 344 Q462 285 382 252Z',
        tint(-21, 432, 333, 322, SHADOW, 0xd4cdd0, W, 0xd6d2d5), 4)
    hair(c, (-36, 380, 165, 448, 352, 439, 453, 333), K, 7, 2)
    mark(c, '151 269 Q158 319 269 335 C332 343 281 398 266 367 '
         'Q263 351 281 358 M415 318 Q396 341 335 342 C307 343 314 382 344 373 '
         'Q359 357 339 353', SHADOW, 3.2)
    hair(c, (244, 262, 259, 303, 273, 316, 310, 337), SHADOW, 4, 1)
    hair(c, (48, 374, 93, 394, 177, 414, 264, 406), SHADOW, 2.4)


def _green_body(c):
    ink(c, '824 146 Q969 -154 1216 -100 L1360 6 L1315 594 L861 601 '
        'Q906 504 923 421 Q744 388 696 265Z',
        tint(885, 221, 1281, 417, W, SILVER, SHADOW, K), 6)
    ink(c, '911 433 Q985 459 1154 337 Q1249 284 1333 395 L1342 601 L832 570Z',
        tint(934, 493, 1270, 380, SILVER, 0xc3bec1, 0xb7b3b7, SHADOW), 5)
    hair(c, (1185, 336, 1232, 345, 1277, 471, 1261, 589), K, 8, 2)
    hair(c, (909, 436, 978, 449, 1049, 443, 1145, 333), K, 9, 2)
    hair(c, (984, 447, 1002, 481, 968, 521, 968, 579), SHADOW, 4)
    ink(c, '691 188 Q776 99 920 41 Q1041 -63 1148 86 Q1213 199 1037 320 '
        'Q920 458 780 387 Q702 362 691 188Z',
        tint(717, 236, 1050, 349, W, PEARL, SILVER, 0x676267), 5)
    hair(c, (810, 377, 866, 433, 990, 380, 1025, 321), K, 11, 1)
    hair(c, (935, 132, 995, 178, 896, 274, 931, 308), K, 7, 2)
    hair(c, (845, 343, 873, 339, 894, 308, 909, 316), SHADOW, 5)
    with place(c, 953, 325, 1, -26):
        oval(c, 0, 0, 74, 39, K)
        oval(c, 0, 4, 70, 35, tint(0, -25, 10, 35, W, SHADOW, SILVER))
        oval(c, 4, 5, 57, 24, tint(8, -11, -5, 21, K, 0x747074))
        hair(c, (-57, 12, -56, -41, 44, -31, 67, 1), K, 4, 1)
    ink(c, '791 337 Q756 336 683 247 L626 365 Q658 450 764 465 '
        'Q807 410 808 347Z', tint(628, 345, 811, 379, 0x74717a, SILVER, SILVER, W), 4)
    hair(c, (641, 331, 646, 442, 735, 386, 763, 443), K, 5, 2)
    hair(c, (775, 348, 796, 366, 756, 407, 763, 443), K, 5, 2)
    hair(c, (650, 394, 668, 437, 729, 429, 751, 469), W, 9, 1)
    ink(c, '963 37 Q1055 -62 1111 -53 Q1239 57 1123 181 L1033 162Z',
        tint(1006, 74, 1143, 144, W, 0x858185, K), 4)
    hair(c, (979, 89, 977, 63, 1004, 41, 1063, 20), K, 5, 2)


def _lock(c, n):
    # Unequal approaches, then a small leftward settle after the bright strike.
    left = key(n, (605,-605), (606,-426), (607,-426), (608,-116), (610,-116),
               (611,-43), (613,-43), (614,-28), (621,0), (626,4), (631,8))
    right = key(n, (603,606), (605,606), (606,499), (607,499), (608,113), (610,113),
                (611,51), (613,51), (614,27), (621,0), (631,-8))
    shake = 7*sin((n-614)*1.68)*(1-ease(n,614,631)) if n >= 614 else 0
    with place(c, left+shake, shake):
        ink(c, '329 260 C413 191 459 84 523 72 Q618 11 658 109 '
            'Q690 196 581 244 L516 183 Q444 367 329 260Z',
            tint(519,78,596,240,0xb5a6a6,EARTH,SHADOW),4)
        hair(c,(477,116,508,61,625,0,652,95),W,12,2,132)
        ink(c, '534 127 Q587 70 626 117 Q677 170 585 221 L545 193Z',
            tint(552,178,647,112,W,PEARL,0xaca4a4),3.2)
        hair(c,(546,144,577,70,673,116,633,183),K,7,2)
        _white_body(c)
        youth(c, 369, 210, .983, -1+shake*.24)
        ink(c, '161 353 Q211 281 271 325 L374 421 L461 440 Q540 545 450 581 '
            'Q247 555 161 353Z', tint(258, 480, 373, 362, SHADOW, EARTH, PEARL), 3.7)
        ink(c, '152 370 Q210 232 319 337 L403 377 Q382 433 309 443 Q246 359 152 370Z',
            tint(316, 303, 269, 423, W, 0xc9c6c9, W, SHADOW), 3.6)
        _mailed(c, 234, 326, 1.05, 17)
        hair(c, (168, 338, 256, 283, 264, 354, 345, 363), K, 5, 2)
        ink(c, '437 250 L470 284 L86 598 L-20 599Z',
            tint(248, 349, 299, 399, 0x8c838a, W, PEARL), 4.2)
        hair(c, (443, 251, 391, 269, 224, 452, -8, 586), SHADOW, 2.6)
        ink(c, '423 224 Q431 204 450 218 L491 280 Q493 309 467 305Z', K, 3.8)
        hair(c, (421, 219, 432, 213, 453, 253, 476, 275), W, 4)
        ink(c, '471 271 L431 220 L577 111 Q607 104 615 151Z',
            tint(483, 207, 506, 238, K, 0xb8b3b7, K), 3.6)
        high_pair(c)
        ink(c, '439 412 C481 398 509 299 489 245 Q517 216 581 213 '
            'C545 269 599 408 527 478 Q468 475 439 412Z',
            tint(466, 348, 579, 383, 0xada7ad, W, W, 0xbbb5b9), 3.7)
        mark(c, '497 259 Q523 232 569 229 M465 366 Q468 422 550 438', SHADOW, 2.3)
        hair(c, (565, 263, 559, 329, 597, 409, 512, 489), K, 8, 2)
        hair(c, (489, 247, 501, 231, 545, 208, 582, 214), K, 5, 1)
        hair(c, (487, 241, 519, 270, 493, 288, 496, 322), K, 5, 1)
    with place(c, right+shake, shake-5*ease(n,618,631)):
        sleeve(c, (694, 362), (680, 445), (532, 495), 136, SILVER)
        _green_body(c)
        elder(c, 758, 207, 1, .2*shake+2*ease(n,623,631), -7+2*shake)
        splayed(c, 1097, 191, .13*ease(n,620,631))
        ink(c, '1054 194 Q1085 130 1035 -42 L1227 -41 Q1145 43 1139 180 '
            'Q1094 215 1054 194Z', tint(1062, 44, 1173, 90, PEARL, SHADOW, K), 6)
        hair(c, (1086, 32, 1110, 8, 1111, 19, 1139, 6), K, 5, 2)
        hair(c, (1094, 70, 1100, 55, 1114, 57, 1132, 57), K, 4, 2)
        ink(c, '12 66 Q115 336 418 458 L392 531 C139 452 42 195 12 66Z',
            tint(142, 371, 241, 254, 0x8b8589, PEARL, W), 4)
        hair(c, (29, 106, 135, 298, 210, 395, 413, 462), K, 5, 1)
        ink(c, '372 552 L409 443 Q427 414 438 448 L396 560Z', K, 4)
        hair(c, (393, 507, 405, 474, 410, 425, 429, 438), W, 3.5)
        low_hand(c, 474, 503)
    if 614 <= n < 631:
        _flares(c, 190, 410, n-612, 1.2)


def _flares(c, x, y, t, radius):
    alpha = 255*(1-ease(t, 3, 18))
    mist(c, x, y, 139*radius, 124*radius, 0xffc4a2, alpha*.4)
    for i in range(17):
        phi = 2.37*i
        dist = (36+i*8)*radius*(.4+.07*t)
        u, v = cos(phi), sin(phi)
        a = 1-.97*(1-phase(t, 0, 15))
        for col, size in [(0xffaf92, 4), (W, 2)]:
            blade(c, x+u*dist*a, y+v*dist*a, x+u*dist, y+v*dist+18*radius,
                  x+1.5*u*dist, y+1.5*v*dist, radius*size, col, alpha)



def _turn_white(c, n):
    if n < 636:
        head, grip, angle, rear_wrist = (351,226,.97,4), (529,279), -51, (557,357)
    elif n < 638:
        head, grip, angle, rear_wrist = (356,229,.98,-6), (489,349), -12, (459,437)
    elif n < 642:
        head, grip, angle, rear_wrist = (268,252,.89,6), (474,420), 4, (425,498)
    else:
        head, grip, angle, rear_wrist = (151,295,.98,-5), (339,482), -7, (401,353)
    at_edge = n >= 642
    ax, ay = head[0]-355, head[1]-218
    rear_elbow = ((393,444) if at_edge else
                  (rear_wrist[0]-98, rear_wrist[1]+62))
    if n < 648:
        sleeve(c, (head[0]-28,364+ay), rear_elbow, rear_wrist, 108, EARTH, ivory=True)
    else:
        sleeve(c, (100,364), (106,186), (202,48), 110, EARTH, ivory=True)
    if at_edge and n < 648:
        lifted(c,400,314,1.03,6)
    with place(c, ax, ay):
        _white_body(c)
    wrist = ((497,320) if n < 636 else (441,358) if n < 638 else
             (423,416) if n < 642 else (289,488))
    sleeve(c, (174+ax,390+ay), (grip[0]-187,451+ay*.49), wrist, 136, EARTH, ivory=True)
    with place(c, ax, ay):
        ink(c,'74 373 Q162 298 263 358 Q223 445 117 424Z',
            tint(131,348,164,427,SHADOW,PEARL,W),3.1)
        _mailed(c,125,365,.76,0)
        ink(c,'296 244 Q150 245 -36 377 Q52 434 155 378 Q235 345 306 414 '
            'Q370 352 446 349 L430 287Z',tint(11,397,328,239,0xa8a0a6,PEARL,W),3.6)
        hair(c,(20,394,152,417,151,306,291,405),K,6,2)
        mark(c,'180 292 Q208 321 300 333 C331 336 306 381 292 357 '
             'Q288 344 303 349 M419 296 Q407 323 344 332 Q316 343 341 357 '
             'Q358 358 349 345', SHADOW,3)
    youth(c, *head, profile=n>=638, anxious=at_edge)
    with place(c, *grip, 1, angle):
        ink(c, '-22 -38 Q-38 -299 -33 -643 L-14 -735 Q31 -431 24 -38Z',
            tint(-35,0,27,0,0x8c8186,W,PEARL), 4)
        hair(c, (3,-50, 1,-278, -13,-316, -16,-676), SHADOW, 4)
        line(c, [(-41,-53),(39,-53)], 24)
        hair(c, (-41,-59, -31,-68, 26,-60, 42,-57), W, 5)
        line(c, [(0,-40),(0,135)], 32)
        if not at_edge:
            folded(c, 0, 80, .98, -3, inward=True)
        folded(c, 0, 0, 1.03)
        ink(c,'-77 -23 L-46 -40 Q-33 -7 -45 25 L-65 30Z',
            tint(-41,-38,-49,24,PEARL,W,PEARL),2.9)
        hair(c,(-53,-35,-44,-12,-49,12,-54,25),K,3.7)
        if n >= 648:
            folded(c,-12,-462,1.17,-22)


def _turn(c, n):
    grad(c, [0x656060, 0x979091, 0xd6d1ce, 0x736967])
    wash(c, 33, W, 91)
    if n < 646:
        with place(c, 0, 102):
            _shutter(c,_horsemen,583,15)
            wash(c, 33, K, 83)
        if n >= 636:
            ink(c, '1015 340 C774 107 394 272 355 61 C352 -33 493 -111 602 -150 '
                'L1320 -162 L1307 310 Q1097 154 1015 340Z',
                tint(604,-79,607,228,0xc5bfc2,W,W,0xafa8aa), 5)
            hair(c, (362,78, 409,243, 775,121, 977,293), K, 15, 2)
        _turn_white(c, n)
    if n < 638:
        with place(c, 65 if n >= 636 else 0, 0):
            _green_body(c)
            elder(c, 804, 191, .91, 4, 28)
            splayed(c, 1096, 191, 1)
            ink(c, '1053 177 Q1080 120 1064 -25 L1245 -42 Q1175 105 1141 216Z',
                tint(1075,54,1193,66, SILVER,PEARL,SHADOW,K), 3)
            hair(c,(1059,178,1091,170,1135,208,1141,214),K,6,2)
            mark(c,'1074 125 Q1082 101 1116 111 M1076 80 Q1094 56 1137 68',SHADOW,3)
            sleeve(c, (790,313), (704,380), (548,476), 152, SILVER)
            ink(c, '679 347 Q743 321 818 392 Q887 297 794 256 '
                'Q739 229 679 347Z',tint(682,333,824,341,W,SILVER,SHADOW),4)
            hair(c,(679,352,742,322,783,389,819,393),K,10,2)
            mark(c,'700 325 Q744 301 808 365 L824 325',SHADOW,3.6)
            low_hand(c, 492, 498, -5)
            ink(c, '528 498 Q355 465 -80 446 L-91 614 Q274 584 528 498Z',
                tint(268,452,291,532,SHADOW,PEARL), 8)
        if n >= 636:
            ink(c, '-35 570 Q788 365 1334 78 L1334 655 L-65 643Z',
                tint(647,300,738,564,SHADOW,W,W), 4)
            loaded(c, [(-84,585,3),(314,474,11),(797,316,19),(1174,142,29),(1383,46,44)],
                   K, 242, 52, 14)
            hair(c, (29,583, 534,422, 795,479, 1462,232), W, 180, 2)
    elif n < 646:
        if n < 642:
            x,y,s = 943, 184, .66
        else:
            x,y,s = 678, 176, .93
        with place(c, x, y, s):
            ink(c, '-10 18 C165 -4 362 201 144 364 Q336 565 411 728 L-118 741 '
                'L-49 382 Q-188 192 -10 18Z', tint(-60,128,151,545,W,SILVER,SHADOW,W), 6)
            hair(c, (-62,347, 38,357, 105,341, 178,306), K, 13, 2)
            ink(c, '-176 220 Q-137 477 230 346 L360 55 L211 5Z',
                tint(119,138,224,333, SILVER, PEARL, SHADOW), 4)
            ink(c, '-112 325 C-312 252 -221 30 -100 34 Q-48 79 52 114 Q-54 141 -112 325Z',
                tint(-173,95,-7,265,SILVER,SILVER,W), 9)
            hair(c, (-101,291, -289,199, -169,67, -116,69), K, 11, 2)
            if n < 642:
                ink(c,'58 29 C93 -156 293 -112 268 8 L241 54 '
                    'Q183 12 116 87Z',tint(126,-87,207,30,SILVER,PEARL,SHADOW),5)
                hair(c,(134,-65,215,-124,297,-42,260,6),K,8,2)
                ink(c,'144 -29 C213 -72 263 -30 259 4 L246 45 '
                    'Q217 20 176 29Z',tint(160,2,253,-12,SHADOW,W,SILVER,SHADOW),4)
                lifted(c,206,31,1.04,-147)
            else:
                sleeve(c,(124,10),(183,27),(289,97),129,SILVER)
                lifted(c,326,104,1.03,113)
            elder(c, 0, 0, 1, 10, -13)
            reach = (367,54) if n<642 else (495,172)
            with place(c, *reach, 1, 27 if n<642 else 57):
                ink(c, '-10 -229 Q16 -363 226 -466 Q60 -303 14 -213 '
                    'L14 37 L-17 37Z', W, 4)
                line(c, [(0,-60),(0,118)], 34)
                line(c, [(-36,-49),(36,-49)], 22)
            sleeve(c, (-36,262), (144,247) if n<642 else (206,266),
                   (reach[0]-50,reach[1]+25), 167, SILVER, True)
            folded(c, *reach, 1.16, -36 if n<642 else -18, inward=True)
            ink(c,'-138 273 Q-185 109 -31 55 Q55 47 87 163 Q11 133 -4 303Z',
                tint(-128,141,8,269,SILVER,0x85858a,W),5.5)
            hair(c,(-140,267,-160,98,-14,25,54,116),K,9,2)
            hair(c,(-12,290,-23,225,10,142,93,155),K,14,2)
    elif n < 651:
        if n < 648:
            ink(c, '367 290 C581 47 818 210 1366 -50 L1340 485Z', W, 6)
            with place(c, -399, -125, 1.14):
                ink(c, '650 343 Q878 168 1248 528 L1298 827 L560 799Z',
                    tint(802,284,1085,593,PEARL,SILVER,SHADOW),5)
                sleeve(c, (799,221), (959,349), (1234,584), 170, SILVER)
                elder(c, 683, 258, 1.12, -11, 2)
                sleeve(c, (496,473), (715,681), (1158,566), 232, SILVER)
                ink(c, '448 506 L423 268 L615 296 L524 500Z',
                    tint(433,300,583,443,SHADOW,SILVER,SHADOW), 6)
                hair(c,(434,282,472,309,565,287,591,343),K,10,2)
                folded(c, 1227,560,1.84,-16, inward=True)
                hair(c,(591,672,808,557,1023,530,1477,352),SHADOW,48,2)
        else:
            with place(c, -164, 44):
                _turn_white(c, n)
            sleeve(c, (618,257), (944,187), (1287,106), 241,SILVER)
            ink(c, '284 592 Q346 94 668 104 L1392 619Z', SILVER, 5)
            ink(c,'538 145 Q717 46 924 145 L838 317 Q712 324 558 362Z',
                tint(541,225,902,268,SHADOW,PEARL,SILVER,SHADOW),5)
            hair(c,(836,306,814,271,838,178,921,145),K,16,2)
            mark(c,'577 190 Q713 111 842 153 L788 242',SHADOW,4)
            sleeve(c, (472,249), (345,188), (255,282), 103, SILVER)
            elder(c, 434, 193, 1.02, 6, 36)
            folded(c, 226,305,1.12,130)
            ink(c, '193 329 Q609 485 1397 2 L1420 185 Q741 669 193 329Z', W, 8)
            hair(c,(203,356,539,543,1055,439,1331,143),K,22,2,164)
            _flares(c, 190, 368, 3+n-648, 1.57)
    else:
        _reverse(c, n)


def _reverse(c, n):
    spray(c, 203, 716, 273, 488, 123, 122, 3.5, W, 176)
    if n >= 661:
        _rise(c, n)
        return
    # The near arm and the plume unwind at different rates as the cloak overtakes them.
    if 653 <= n < 656:
        hair(c, (1191,103, 821,150, 271,240, 113,430), W, 28, 2, 185)
    with place(c, -369 if n<653 else 0, -61 if n<653 else 0, 1.31 if n<653 else 1):
        ink(c, '809 164 Q1001 159 989 645 L709 672 L822 377Z', SILVER, 5)
        with place(c, -77*ease(n,655,660), 0):
            sleeve(c, (857, 207), (912, 209), (977, 194), 88, SILVER)
            ink(c, '1005 190 Q1140 144 1205 101 Q1151 178 1006 207Z', PEARL, 3)
            folded(c, 1000, 193, .48, -15, inward=True)
        if n < 653:
            hem = '828 196 C1045 300 1280 71 1430 -140 L1432 341 Q1071 731 809 242Z'
        elif n < 656:
            hem = '828 196 C953 164 965 302 994 614 L425 621 Q1008 342 828 196Z'
        elif n < 659:
            hem = ('828 196 C1184 190 927 407 836 638 L-40 633 L-30 500 '
                   'C289 438 926 609 828 196Z')
        else:
            hem = ('828 196 C1085 215 1082 388 1026 605 Q709 669 392 536 '
                   'C161 425 -33 505 -65 390 C175 397 917 714 828 196Z')
        ink(c, hem, tint(825,212,934,552, 0x6e6769,W,W,0xb1a9a8), 5)
        hair(c, (872,202, 1090,253, 916,425, 926,616), SHADOW, 8, 2, 68)
        elder(c, 757, 186, .62, 14, 12 if n>=659 else -41, True)
        if n < 659:
            hair(c, (794,67, 810,3, 969,72, 669,98), K, 40, 2)
            hair(c, (801,73, 812,49, 847,40, 855,80), SHADOW, 3, 2)
            hair(c, (776,73, 809,56, 806,43, 860,61), K, 15, 1)
        ink(c, '785 107 C803 58 871 108 864 154 L904 229 Q829 277 792 240Z',
            tint(786, 154,873,122,W, 0x8d888c,SHADOW), 3)
        hair(c, (791,212, 834,214, 854,192, 874,196), K, 4, 2)
        if n<653:
            ink(c, '771 131 Q798 268 724 225 Q717 148 771 131Z', PEARL, 2)
        target = (510,339) if n < 659 else (585,244)
        if n < 659:
            long_fingers(c, 516, 342, .81, 1, 0)
            sleeve(c, (762,286), (680,340), target, 119, 0x898691, True)
        else:
            folded(c, 568, 248, .84, -146)
            sleeve(c, (762,286), (678,318), target, 113, SILVER, True)
        ink(c, '646 310 L736 220 Q842 195 830 331 Q740 278 646 310Z',
            tint(683,229,813,306,W,SILVER,SHADOW), 4)
        hair(c, (646,309, 710,269, 819,302, 831,334), K, 15, 2)
        hair(c, (677,291, 707,252, 780,267, 818,292), K, 5, 1)
    if n < 653:
        ink(c, '-100 617 Q70 289 606 192 Q65 387 573 590Z', W, 2)
        _flares(c, 91, 435, 5, 2.2)
    elif n < 656:
        _flares(c, 91, 435, 10, 1.4)
    else:
        hair(c, (1002,159, 1095,115, 1178,132, 1232,47), W, 3, 1, 188)



def _medallion(c, x, y, size, turn):
    with place(c, x, y, size, turn):
        oval(c, 0, 0, 32, 21, K)
        oval(c, 0, -2, 30, 18, PEARL)
        oval(c, 0, -3, 23, 15, tint(0,-16,6,9,SHADOW, SILVER))
        hair(c, (-29,-1, -21,-34, 21,-24, 35,-2), K, 3, 2)


def _rise(c, n):
    if n < 663:
        ink(c, '757 243 C1071 5 1438 302 940 728 L725 690 '
            'Q1036 489 709 273Z', tint(789,180,1144,449,K,SHADOW), 7)
        ink(c, '289 283 Q626 51 1442 89 L1442 248 Q734 127 289 283Z', W, 0)
        hair(c, (325,271, 457,159, 766,105, 988,103), K, 8, 2)
        ink(c, '703 250 Q805 163 885 293 Q958 349 813 488 L800 629 L582 603 '
            'Q673 478 612 398 Q588 277 703 250Z', tint(599,309,862,477,W,SILVER,SHADOW), 5)
        _medallion(c, 710, 353, 1.71, -55)
        sleeve(c, (616,288), (520,321), (410,267), 104,SILVER)
        folded(c, 381,265,.8,160, inward=True)
        ink(c,'533 275 Q593 278 649 236 L655 313 Q600 311 531 364Z',
            tint(522,312,654,306,PEARL,SILVER,0x85818a),4)
        hair(c,(533,362,578,321,611,312,666,311),K,7,2)
        elder(c, 710, 203, .6, 11, 20)
        long_fingers(c,686,108,.88,4,1)
        sleeve(c, (858,238), (829,181), (685,111), 132,SILVER, True)
        ink(c, '-49 335 Q260 205 861 631 L-62 656Z',
            tint(50,337,494,473, K,SHADOW,W), 7)
        hair(c, (-44,354, 201,187, 614,502, 803,621), K, 21, 2)
        return
    if n < 666:
        x,y,s = 657,221,2.45
    elif n < 668:
        x,y,s = 695,173,1.49
    else:
        x,y,s = 744, 146, 1
    with place(c, x, y, s):
        with place(c, -744, -146):
            _upright(c,n)


def _streamer(c, n, x, y, low):
    """Keep the collar fixed as opposing waves run out to the free edge."""
    settle = ease(n, 745, 776)
    f = n*.36
    a, b = 37*sin(f), 74*sin(f-1.7)
    if low:
        a = a*(1-settle)-16+137*settle
        b = b*(1-settle)-32+275*settle
    with place(c, x, y, .95-.29*settle if low else 1):
        start = 74 if low else 116
        edge = 281+27*sin(f*.74)
        path = (f'-14 28 C80 {a-61} 220 {b-94} {edge} {b} '
                f'C214 {b-83-54*sin(f)} 188 {b+113+64*sin(f)} 104 {a+start} Q35 {a+start-32} -39 {start}Z')
        ink(c, path, tint(145,b-54,138,b+92, 0x322d34,SHADOW) if n<668 else
            tint(70,a+start,151,b-36, 0x78737b, PEARL,W), 2.7)
        hair(c, (-14,28, 80,a-61, 220,b-94, edge,b), K, 7, 2)
        hair(c, (47,57, 115,a+66, 189,b-55, edge-18,b-21), SHADOW, 3, 1)
        hair(c, (29,69, 74,a+9, 105,a+82, 138,b+63), SHADOW, 2, 1)


def _upright(c,n):
    anticipate = ease(n, 676, 695)
    bend = ease(n, 704, 710)
    _streamer(c, n, 756,136,False)
    if n >= 663:
        ink(c, '750 365 L820 357 L850 484 L886 502 L873 513 L801 509 '
            'L781 425Z', tint(765,439,862,418,SHADOW, PEARL, SILVER),3.7)
        ink(c, '693 225 Q794 235 820 341 Q876 405 838 426 Q739 399 714 360 '
            'L653 415 L566 386 Q636 325 647 277Z',
            tint(658,257,731,410, W,PEARL,0x91898c),3.8)
        hair(c,(740,370, 753,403, 795,379, 846,429), K, 7, 2)
        mark(c, '708 323 L716 368 M614 325 Q719 406 701 391 M744 340 Q777 325 804 319', K,3)
        ink(c, '665 233 Q764 217 814 323 Q768 319 719 358 L614 315Z',
            tint(642,254,758,349, W,PEARL,SILVER), 3)
    with place(c, 748,244, 1, 4-7*anticipate-17*bend):
        with place(c, -748,-244):
            swing = 68*cos(n*.29)+65*bend
            ink(c, f'676 225 Q690 288 {644+swing} 393 Q719 363 {732+swing} 378 '
                'Q727 278 736 223Z', tint(693,230,743,396, W,PEARL,SHADOW),3)
            target = (755,55-5*anticipate)
            sleeve(c, (694,157),(665,66),(718,target[1]+7),73,SILVER,True)
            ink(c, '646 224 Q635 139 730 143 Q793 163 810 113 '
                'Q822 183 756 254 Q698 229 646 224Z',tint(635,212,807,138,W,SILVER,SHADOW),4.6)
            ink(c, '643 209 Q695 170 770 228 L760 257 Q713 225 653 238Z',
                tint(689,193,685,249,SHADOW,PEARL,W),3.6)
            _medallion(c,717,165,.76,-20)
            elder(c, 748,126,.373,16-7*anticipate,22)
            with place(c, *target, 1, 8*anticipate):
                ink(c, '0 0 Q-117 83 -165 212 Q-121 154 14 4Z',
                    tint(-84,106,-56,133,SHADOW,W,PEARL),3.7)
                hair(c,(0,0,-48,57,-131,118,-165,212),K,6,2)
                line(c,[(-39,6),(-14,32)],14,K)
            folded(c, target[0]-23, target[1]+7,.39,-24, inward=True)
            folded(c, *target,.43,-121)
            sleeve(c,(798,170),(793,76),(763,target[1]+11),68,SILVER,True)


def _mist_field(c,n):
    grad(c,[0x443f40,0x77716e,0xb5b0ac,0xf2eeeb,0x8f8887])
    wash(c,25,W,189,-210+1.1*(n-646),46,1560,490)
    wash(c,62,K,113,-264, -275,2012,524)
    wash(c,12,W,151,91, 147,1534,411)
    spray(c,33,600,182,494,93,102,2,W,143)
    if n<668:
        return
    birth = ease(n,725,788)
    mist(c,1240,441,302,268,K,143*birth)
    mist(c,151,431,541,269,W,81)
    for j in range(4):
        t = n*.05+j
        x,y = 1133+81*cos(t),445-83*j
        mist(c,x,y,99+27*j,113,W,96)
    wash(c,62,K,76*birth,-204,123,1642,561)
    for i in range(9):
        x,y = 85+i*146,466+29*sin(i*3.8)
        hair(c,(x,y, x+46,y-46, x+77,y-83, x+19,y-84), RED,16,2,74)
        hair(c,(x+42,y-37, x+38,y-57, x+72,y-87, x+40,y-77), EARTH,9,2,123)
        mist(c,x,y,170,121,W,109)
    wash(c,62,K,99,-192,107,1642,364)
    for i in range(16):
        x = 974+173*cos(11*i)-34*sin(.02*n+i)
        y = 337+123*sin(i*4.5)
        mist(c,x,y,112,114,W,89)
    wash(c,62,K,102*birth,603,115,889,576)


def _ground(c,n):
    mark(c, '-1010 467 Q319 478 1093 465 L1991 437 L2061 1062 L-1143 1144Z',
         tint(563,454,581,762, 0xbcb6b2, SHADOW, K),a=187)
    wash(c,62,K,152,-843,437,2750,431)
    wash(c,12,W,124,-895,384,3125,288)
    loaded(c,[(177,537,3),(198,431,9),(219,298,11),(239,193,6),(245,144,2)],
           K,243,29,11)
    hair(c,(198,242,213,205,246,225,268,196),K,19,2)
    spray(c,52,224,271,14,84,113,5)
    spray(c,21,188,522,64,18,108,4)
    hair(c,(939,423,960,446,993,481,1009,513),SHADOW,16,2,191)
    for j in range(3):
        x = -357+j*792
        hair(c,(x,531,x+114,582,x+102,528,x+257,565), RED,21,2,74)
    mist(c,177,479,261,186,W,144)
    for x,y in ((176,465), (1013,487), (61,502), (1152,477)):
        for j in range(6):
            u = x+49*sin(j*93+x)
            hair(c,(u,y,u-83+31*j,y-31,u+32,y-45,u-55+20*j,y-74+42*cos(x+j)),SHADOW, 26,1,55)
        spray(c,19,x,y-8,81,32,58,4,SHADOW,105)
    mist(c,628,519,511,54,K,141)
    hair(c,(464,515,547,524,747,515,885,507),K,23,2,91)


def _fallen(c, n):
    # Parallax reveals discarded helmets and two silhouettes below the action.
    for x, y, angle, side in [(-147,586,-8,1), (1546,551,2,-1)]:
        with place(c, x, y, 1, angle, side < 0):
            ink(c, '-353 8 Q-81 -118 111 -7 L443 141 L-333 168Z',
                tint(-80,32,132,111,SHADOW,K,0x241f23),9)
            oval(c,64,-13,99,77,tint(89,-72,147,64,SHADOW,K))
            oval(c,64,-13,99,77,K,222,6)
            _mailed(c,36,-76,1.4,23)
            hair(c,(-83,-46,-17,-116,77,4,119,117),K,47,2)
            spray(c,64,119,-64,181,37,219,5,K,159)
    with place(c,945,658,.68,92):
        youth(c,0,0,1)
        mist(c,4,-14,346,328,K,213)
    for i in range(13):
        y = 684+46*sin(i)
        x = 215+i*117+40*sin(i*11)
        r = 87+47*sin(i*3.42+n*.21)
        hair(c, (x,y,x-89*cos(i),y-r*.72,x+92,y-r,x+28,y-r),0xd0714b,23,2,120)


def _spirit(c, n):
    if n < 742:
        return
    born = ease(n,742,779)
    for j in range(11):
        x,y = 677+21*sin(j*3.57),229+25*cos(46*j)
        swing = 47*sin(j*.31+(n-744)*.31)
        hair(c, (x,y,586+swing,137-218*born,947-swing,277-159*born,
                 851+149*cos(j*.62),220-488*born), SHADOW, 16, 2, 66*born)
        hair(c, (544,230,492,146-born*8,660+swing,128-born*127,695,137-born*290),
             SHADOW,6,1,31*born)


def _kneel(c,n):
    drop = 1-ease(n,711,717)
    bow = ease(n,762,778)
    _streamer(c, n, 683,196,True)
    line(c,[(666,286),(749,199)], 12,SHADOW)
    line(c,[(702,224),(729,250)], 9,K)
    ink(c, '648 324 Q796 307 828 455 Q788 527 725 477 L560 416 L547 377Z',
        tint(609,316,736,472, W, PEARL, 0xc0babc),3.8)
    hem = 48*sin(n*.28)*(1-bow)
    ink(c, f'650 334 Q763 324 {803+hem} 414 C819 389 851 441 837 459 '
        'Q797 421 668 446Z',tint(736,326,756,448, W,SILVER,0x817981),3)
    hair(c,(678,366,697,378,677,412,690,440),SHADOW,4,1)
    with place(c, 674,346,1, -16*bow):
        with place(c, -674,-346):
            ink(c, '585 243 Q699 175 726 309 C759 411 595 372 561 302Z',
                tint(633,248,700,351,W,SILVER,SHADOW),4.6)
            mark(c,'596 327 Q676 393 730 328 Q690 416 596 327',PEARL)
            hair(c,(602,327,636,368,722,368,735,320),K,3.6,2)
            _medallion(c,618,340,.76,24)
    grip = (550+9*drop, 282+13*bow-24*drop)
    with place(c, *grip, 1, 12*drop):
        ink(c,'-9 0 Q-58 100 -4 202 Q-22 107 21 0Z',
            tint(-35,80,9,87, SHADOW,W),3)
        line(c,[(-4,25),(7,-29)],18,K)
        line(c,[(-22,28),(11,34)],13,K)
    elbow = (534-22*drop, 318-32*drop)
    sleeve(c,(602,278),elbow,(grip[0]-16,grip[1]+17),71,SILVER,True)
    elder(c, 600+10*drop-22*bow, 256-27*drop+57*bow,.427, 15-44*bow,
          14*sin(n*.2),bow>.5, 10*bow)
    near = (671-27*bow,312+28*bow-18*drop)
    sleeve(c,(676,263),near,(grip[0]+17,grip[1]-7),72,SILVER,True,ivory=True)
    folded(c,grip[0]-6,grip[1]+13,.395, -19)
    folded(c,grip[0]+2,grip[1]-13,.421,-163)
    with place(c, *near, 1, 3+19*bow):
        ink(c, '-31 -29 C-11 -81 30 -61 46 -22 Q6 -43 -31 -16Z',
            tint(14,-53,6,-22,W,PEARL,SILVER),3.3)
        hair(c,(-31,-16,1,-39,33,-31,46,-17),K,5,1)


def _down_pose(n):
    """Rise onto the elbow before the hand comes up. Release in reverse order."""
    lift = ease(n,669,694)
    drop = ease(n,747,768)
    x = 425+55*lift-109*drop
    y = 335-32*lift+151*drop
    return x, y, drop


def _down(c,n):
    x,y,drop = _down_pose(n)
    ink(c,'666 481 Q655 444 676 414 L766 406 L824 491 Q856 482 857 463 '
        'L870 480 L830 519 Q794 489 666 481Z',tint(757,421,815,506,PEARL,SHADOW,K),3.6)
    ink(c,'507 475 Q590 292 627 425 L668 474 L552 492Z',
        tint(577,386,627,438,W,0xaba4a8,K),3)
    mark(c,'579 407 L613 421 M570 428 L598 444 M601 399 L577 444 M587 401 L569 435',
         SHADOW,1.6)
    ink(c,'626 452 C679 429 746 338 792 474 Q801 488 768 493Z',
        tint(658,421,747,452,PEARL,0xaf7a74,EARTH),3.8)
    ink(c,'547 449 Q613 472 694 416 Q750 415 778 501 '
        'Q733 497 651 513 Q602 524 547 510Z',tint(672,433,693,514,PEARL,SILVER,SHADOW),3.5)
    mark(c,'631 454 L683 487 M659 447 L708 469 M687 431 L728 451 M620 472 L691 447 '
         'M655 484 L726 460 M685 452 L719 436',SHADOW,1.6)
    ink(c,'535 468 Q633 440 648 500 Q631 541 536 506Z',PEARL,2.7)
    reach = ease(n,678,704)
    fall = ease(n,745,756)
    target = (482+112*reach+7*fall,488-167*reach+142*fall)
    elbow = (368+175*reach,489-101*reach+44*fall+38*drop)
    appeal(c, *target, reach, fall)
    sleeve(c, (x+24,396+71*drop), elbow, target, 57, EARTH, True, ivory=True)
    with place(c,572,474,1,-53*drop):
        ink(c,'-114 -138 Q-92 -193 -50 -120 L32 -24 '
            'Q7 7 -31 22 C-100 -6 -154 -92 -114 -138Z',
            tint(-77,-122,-23,0,SILVER, W),3)
        ink(c,'-139 -117 C-156 -49 -93 13 -31 -70 L-18 -113 Q-53 -170 -139 -117Z',
            tint(-128,-118,-41,-31,PEARL,SHADOW,W),3)
        mark(c,'-125 -115 Q-112 -75 -53 -129 M-90 -62 Q-80 -81 -58 -96',SHADOW,1.8)
    if n < 753:
        with place(c,x,y,1,-17+17*ease(n,668,702)-23*drop):
            ink(c,'-25 35 L-20 67 Q-4 71 44 47 L29 21Z',W,2)
            ink(c,'-13 -69 C-12 -38 -91 -9 -35 35 Q-52 46 -59 28 Q-50 61 -30 47 '
                'Q0 59 23 41 Q46 75 69 12 Q44 38 56 3 Q69 -34 -13 -69Z',
                tint(-30,-27,-4,55,W,0xb9b4b7,0x827a7f),2.8)
            hair(c,(-16,-29,-48,-11,-35,31,-20,44),K,7,2)
            hair(c,(-15,-28,14,-27,33,-13,28,28),K,4,2)
            mark(c,'-13 -64 Q-9 -84 -19 -88 Q-23 -64 -5 -76',K,1.8)
        shoulder = (x+59,y+81-45*drop)
    else:
        youth(c, x+3,y-9,.405,-44-43*drop,True,True)
        shoulder = (x+61,y+81-73*drop)
    sleeve(c, shoulder, (540-23*drop,490), (639,505), 63, EARTH, ivory=True)
    with place(c,*shoulder,.99,-8-47*drop):
        ink(c,'-5 -17 C-51 12 -45 77 -32 95 Q7 125 47 73 C35 19 25 -44 -5 -17Z',
            tint(-23,8,32,102,SILVER,W,0xa59b9e),3)
        _mailed(c,-19,8,.58,-8)
        _mailed(c,-27,47,.57,0)
        hair(c,(-51,31,-19,-59,8,-32,32,-7),K,7,2)
    folded(c,655,501,.41,-15)
    mist(c,386,398,336,260,W,155-87*ease(n,669,716)+115*drop)


def _last(c,n):
    _mist_field(c,n)
    if n < 668:
        _rise(c,n)
        return
    widen = ease(n,698,810)
    s = 1.06-.596*widen
    with place(c, 618+14*widen, 306+43*widen, s):
        with place(c, -620,-308):
            _ground(c,n)
            if n<711:
                _rise(c,n)
            else:
                _spirit(c,n)
                _kneel(c,n)
            _down(c,n)
            _fallen(c,n)
    mist(c,182,327,342,286,W,86*(1-widen))
    wash(c,62,K,17+38*widen)


def combat(c,n):
    if n < 558:
        _stampede(c,n)
    elif n < 632:
        _meeting(c,n)
    elif n < 666:
        _turn(c,n)
    else:
        _last(c,n)
