"""The two reaching figures and the submerged crowd in the dry riverbed."""
from math import atan2, degrees, hypot, radians, sin, cos
from random import Random

from xcm.engine.brush import place, key
from ..characters.strokes import hair, mark, shape, wash as tint
from .current import eddy
from .reed import (K, W, blade, ease, fill, grad, line, loaded, mist, orb, phase,
                   sheet, spray, wash)

BONE = 0x484547
DARK = 0x08070a


def _bone(c, a, b, r):
    """A bowed shaft with a flared condyle. Endpoints stay on the joint."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    with place(c, *a, r, degrees(atan2(dy, dx))):
        length = hypot(dx, dy)/r
        if length<2:
            return
        m, k = length*.58, length-2
        shape(c, f"-1 0 Q-1 -2 1 -1.7 Q{m} -0.43 {k} -1.24 "
              f"Q{length+1} -2.8 {length+1} -0.2 Q{length+2} 1.53 {k} 1.4 "
              f"Q{m} 0.34 2 0.85 Q0 2.5 -1 0Z", BONE, .61, DARK)
        hair(c, (-1,0, 1,2.7, 2,.24, m,.65), DARK, .92, 2)
        hair(c, (length,-1.2,k,-2.1,m,.12,1,-1.2), DARK, .53, 1)
        hair(c, (1,-.65,2,-1.5,m,.04,k,-.5), W, .51, 1, 53)


def _arm(c, root, elbow, wrist, size, roll, grasp):
    _bone(c, root, elbow, size*4.7)
    x, y = wrist
    dx, dy = x-elbow[0], y-elbow[1]
    f = 3*size/max(1, hypot(dx, dy))
    for j in (-1, 1):
        _bone(c, (elbow[0]-dy*f*j, elbow[1]+dx*f*j),
              (x-dy*f*j*.64, y+dx*f*j*.64), 2.17*size)
    with place(c, x, y, size, roll):
        for i in range(5):
            h = (0, 7, 10, 8, 5)[i]
            p = (0, 0)
            for j, length in enumerate((17, h+5, h*.68+3, h*.47+2)):
                angle = (i-2)*.178+(.4 if i==4 else 0)+j*j*grasp*.148+.07*cos(i*4)
                q = (p[0]+sin(angle)*length, p[1]-cos(angle)*length)
                _bone(c, p, q, 1.44-.21*j)
                p = q


def _skull(c, x, y, s, pitch, turn, gape):
    """Lead with the temple in profile. The lower row follows a separate hinge."""
    with place(c, x, y, s, pitch):
        grey = tint(-40, -27, 16, 39, 0x615d5d, BONE, 0x39363b)
        shape(c, "-34 4 C-45 -21 -29 -44 0 -44 C21 -45 45 -29 35 -7 "
              "Q40 0 34 7 L31 19 Q26 29 7 26 L-10 24 Q-15 10 -27 12Z", grey, 1.35)
        hair(c, (-31,9,-47,-15,-31,-48,8,-44), DARK, 4.6, 2)
        hair(c, (38,-6,42,-21,34,-37,8,-43), DARK, 2.3, 2)
        with place(c, -30+8*turn, 4, .45+.47*turn):
            mark(c, "-7 6 C-18 -19 18 -25 19 -3 Q10 -2 10 7 L19 15", K, 1.4)
            hair(c, (8,-14,15,-13,20,-8,18,-2), K, 3.3, 2)
        with place(c, -13+17*turn, 9):
            mark(c, "-8 -4 Q4 -10 13 0 L8 18 L-4 16 Q1 7 -8 -4", K)
            hair(c, (-9,0,6,-6,3,14,15,16), DARK, 3.8, 2)
            with place(c, -1, 4, 1, 32*gape):
                shape(c, "-7 -2 Q1 4 6 11 L12 17 Q23 21 32 15 L31 25 Q23 31 6 24 "
                      "Q-4 24 -7 -2Z", BONE, 1.5)
                hair(c, (-5,-1,-7,17,7,29,28,28), K, 3.2, 2)
                for i in range(4):
                    blade(c, 12+5*i, 17, 13+5*i, 21, 14+5*i, 25, 1.5)
        for side in (-1, 1):
            scale = 1-.99*turn if side>0 else 1-.13*turn
            with place(c, 15*side+28*turn, -5, scale, 4*side, side>0):
                mark(c, "-12 -4 Q-3 -7 5 -13 Q12 -16 11 2 Q9 14 0 12 Q-15 9 -12 -4", DARK)
                hair(c, (-11,-3,-17,4,-3,14,4,11), DARK, 2.4, 2)
                hair(c, (9,-17,6,-10,15,-4,8,5), DARK, 1.6, 1)
        with place(c, 2+30*turn, 6, 1-.22*turn, 6*turn):
            mark(c, "-8 9 Q-3 2 -1 -8 Q3 2 7 9 L1 8 L0 5 L-2 10Z", DARK)
        for j in range(6):
            x0 = 1+10*turn+j*(5-turn)
            blade(c, x0, 16+3*sin(j), x0-1, 23, x0-3, 28, 1.9)
        hair(c, (1+13*turn,26,17,29,31,25,32,22), K, 2.5, 2)
        spray(c, 57, -31, -16, 6, 14, 131, 1.36, K, 169)


def _chest(c, x, y, scale, angle, turn, sweep):
    a = radians(angle)
    def joint(u,v):
        return x+scale*(u*cos(a)-v*sin(a)), y+scale*(u*sin(a)+v*cos(a))

    with place(c, x, y, scale, angle):
        for i in range(10):
            with place(c, -8-9*turn+6*cos(.41*i), 15+i*11, 1, 6*sin(2*i)):
                shape(c, "-9 -5 L8 -3 Q5 0 8 4 L-6 7 L-12 1Z", BONE, 1.6)
        for i in reversed(range(6)):
            with place(c, 0, 9+i*13, (1-i*.054), -8*sin(i)):
                mark(c, "-35 3 Q-41 -13 -15 -12 Q31 -15 38 2 Q30 18 -3 22 Q-29 19 -35 3", BONE)
                for side in (-1,1):
                    edge = (38+4*sin(i*1.74))*side
                    hair(c, (edge, -6, edge, 18, 15*turn+side*11, 22, 15*turn, 3), K, 10, 2)
                    hair(c, (edge, 0, edge-3*side, 15, side*21, 16, 15*turn, 5), W, 1.85, 2, 60)
        hair(c, (18*turn,0,23*turn,23,11*turn,55,19*turn,81), K, 5, 2)
        for side in (-1,1):
            _bone(c, (13*turn,6), (side*42,-5), 3)
        hair(c, (-37,-3,-55,21,-20,76,-11,81), DARK, 8.4, 2, 228)
        for i in range(4):
            hair(c, (-4,6+i*16,1,14+i*15,10,12+i*15,25,2+i*15), K, 5, 2, 213)
        spray(c,51,-24,16,19,11,98,3,K,166)
    for side, (elbow, wrist, roll, curl) in zip((-1,1), sweep):
        _arm(c, joint(side*42,-5), elbow, wrist, scale, roll, curl)


def _river(c, n):
    travel = phase(n, 338, 419)
    q = ease(n, 400, 418)
    bank = key(n, (338,325),(346,327),(355,211),(364,168),(373,249),
               (381,282),(395,358),(409,453),(419,654))
    def ridge(x):
        return (bank+92*sin(.005*x-21*travel+2.8)+37*cos(.003*x+14*travel)
                +540*(1-ease(n, 332, 345)))

    knots = [(x, ridge(x), 16+10*sin(x*.01+7*travel)) for x in range(-70,1360,11)]
    fill(c, [(x,y) for x,y,_ in knots]+[(1360,800),(-70,800)], 0x514d51)
    loaded(c, knots, 0x565255, 220, 39, 27)
    for row in range(3):
        rng = Random(39+row)
        pts = [(x, y+72*row+88+32*sin(.009*x+row), 18) for x,y,_ in knots]
        loaded(c, pts, K, 45+row*20, 104+row, 7)
        for j in range(18-row*4):
            x0 = rng.uniform(-70,1910) if j%3==0 else x0+rng.uniform(48,160)
            x = (x0+(1700+420*row)*travel)%2040-350
            y = ridge(x)+row*122+rng.uniform(-22,70)+16*sin(j+n*.108)
            size = rng.uniform(.39,1.07)+.35*row
            with place(c,x,y,size,rng.uniform(-45,42)+9*sin(j+travel*5)):
                ink = rng.choice((0x19171c,0x100e12,0x373436,0x353237))
                mark(c, "-45 7 C-53 -24 -19 -60 15 -43 Q48 -29 44 6 Q15 21 -45 7", ink)
                for k in range(3):
                    hair(c, (-43,4,-40,-44,27,-79+10*k,46,1), K, 4+2*k, 2, 157)
                spray(c, 28+j, -21, -37, 16, 9, 53, 5, K, 180)
                for d in (-1,1):
                    mist(c, d*17, -10, 13, 14, W, rng.uniform(0,62))
                    if rng.random()<.37:
                        shape(c, "-24 -5 Q-34 -18 -17 -25 Q-6 -27 -6 -6 L-13 -1Z" if d<0
                              else "10 -21 Q21 -29 23 -16 L29 -10 Q17 -1 5 -4Z", W, 0, a=rng.randrange(48,186))
                hair(c, (-53,1,-46,18,19,17,58,4), K, 7, 2)
                hair(c, (-45,6,-25,23,42,-2,72,5), 0x363236, 14, 2, 222)
                hair(c, (-59,2,-20,31,47,-9,73,-6), K, 5, 2, 154)
                hair(c, (-32,-27,-44,1,5,2,11,18), K, 10, 2, 180)
        mist(c, 688, 225+row*150, 979, 179, K if row else W, (90 if row else 54)*ease(n,332,351))
    wash(c, 24, K, 57*ease(n,332,351), -481+390*travel,-70,1770,875)
    mist(c, 605, 613, 1144, 317, K, 159*ease(n,332,351))
    if q:
        sheet(c, 0xece8e2, 248*q)
    spray(c, 18, 390+509*travel, 169+91*cos(9*travel), 163, 86, 268, 6, K, 176*ease(n,335,349)*(1-q))


def _rise(c,n):
    # The second figure enters behind the near one and pitches towards us.
    x = key(n,(345,-245),(354,52),(360,161),(365,341),(370,537),(376,724),(381,811),(388,603))
    y = key(n,(345,618),(354,311),(360,124),(366,45),(370,29),(374,83),(381,171),(385,836),(390,1125))
    s = key(n,(347,.92),(357,1.53),(365,2.96),(375,4.9),(385,5.74))
    turn = ease(n,351,366)
    angle = key(n,(355,6),(361,21),(369,48),(375,27),(383,53))
    cx = x-s*(12+29*turn)
    cy = y+s*(51+8*sin((n-355)*.43))
    elbow = (cx+s*109, cy+s*key(n,(352,54),(358,68),(363,41),(365,34),(370,-6),(382,-23)))
    wrist = (cx+s*191, cy+s*key(n,(347,-121),(355,-61),(360,99),(363,32),(367,-47),(376,-80),(384,-81)))
    sweep = (((cx-114*s,cy+24*s),(cx-163*s,cy-12*s),-128,.8),
             (elbow,wrist,key(n,(354,25),(360,149),(363,81),(365,33),(371,7),(381,47)),.92))
    _chest(c,cx,cy,s,angle,turn,sweep)
    _bone(c,(cx,cy),(x-s*18,y+s*11), 7.4*s)
    for i in range(5):
        p = i*.2
        with place(c, cx*(1-p)+(x-18*s)*p, cy*(1-p)+(y+11*s)*p,s,angle):
            hair(c,(-12,-2,-6,1,5,3,10,-2),K,7,2)
    _skull(c,x,y,s,key(n,(352,-6),(360,-27),(365,-4),(374,11),(382,9)),
           turn,key(n,(352,.21),(361,1),(365,.84),(370,.08),(376,.22),(382,.84)))


def grave(c,n):
    grad(c, [0xf8f6f3,0xdfdad6,0xf5f2ec])
    if n<351:
        eddy(c,n)
        sheet(c,0xe3deda,255*ease(n,335,351))
    wash(c,22,0xa49995,34)
    if n<355:
        x = 1294-109*(n-323)
        loaded(c, [(x+22*i,126+162*sin(i*.044+1.23), 2+112*sin(i*.024)) for i in range(131)],
               0x423e43,221*ease(n,323,337)*(1-ease(n,342,355)),47,29)
    if 332<=n<419:
        _river(c,n)
    if n>=419:
        sheet(c, 0xece8e2)
    if 346<=n<387:
        _rise(c,n)
    if 341<=n<370:
        p = phase(n,342,369)
        x = 342+308*p**1.4
        y = key(n,(341,831),(349,497),(353,339),(356,352),(361,478),(367,696),(370,825))
        s = 1.88+3.3*p
        cx,cy = x-11*s,y+42*s
        _chest(c,cx,cy,s,12,0,(((x-86*s,cy+37*s),(x-151*s,cy+29*s),-56,.41),
               ((x+91*s,cy-51*s),(x+137*s,cy+13*s),121,.58)))
        _skull(c,x,y,s,-11+25*p,.53*(1-p),.67-.32*p)
    if 341<=n<354 or 372<=n<395:
        t = n-341 if n<354 else n-372
        x = (1615-103*t if n<354 else -335+131*t)
        y = (64+34*t if n<354 else 355-15*t+max(0,t-8)**2*7)
        _arm(c, (x-644,y+713), (x-332,y+253),(x,y),3.61,32+3*t,.44+.41*sin(.7*t))
    if 366<=n<385:
        _skull(c, 1584-96*(n-366), 492+2.94*(n-374)**2, 3.7, -11,.65,.25)
    if 381<=n<395:
        u = n-381
        _arm(c, (1200-46*u,834),(128+79*u,359+2*u*u),(628+72*u,656),5.14,57,.5)
    if 387<=n<=408:
        t = (n-387)/21
        with place(c, 742+215*t, 652-299*sin(t*3), .57, -14):
            _chest(c,0,0,1,4,0,(((-72,56),(-109,82),-66,.7),
                   ((56,-35),(21+108*t,-136+259*t),26+112*t,.83)))
            _skull(c,0,-37,1, -9,.32,.7)
    if 378<=n<398:
        spray(c,74,1005-17*(n-378),459-18*(n-378),171,92,490,13,K,232)
    if 341<=n<=398:
        wash(c, 209, K, 34, -250+3*(n-341),-121,1703,883)
        mist(c, 731, 617, 994, 276, K, 131)
    if n>=399:
        x = 1409-1911*phase(n,399,427)
        y = 170+5*(n-399)
        pts = [(x+i*21,y+9*cos(.071*i),min(44,i*3)) for i in range(108)]
        loaded(c, pts, 0x302d31, 242, 6, 34)
        loaded(c, [(a,b+7,w*.34) for a,b,w in pts], K, 223, 8, 16)
        spray(c,83,x+735,y-28,258,21,400,7,K,205)
