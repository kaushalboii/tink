"""Origins of Nian and Sha. All cues use display-order source frame numbers."""
from math import sin, cos
from random import Random

from xcm.engine.brush import key, place
from ..characters.strokes import hair, mark, wash as tint
from .reed import K, W, blade, ease, grad, mist, orb, phase, sheet, spray, wash
from .current import eddy
from .river import grave


def _petal(c, x, y, scale, angle, fold, strength=230):
    """Turn a dry tip over a wet heel. The two veins share its bend."""
    with place(c, x, y, scale, angle):
        c.scale(fold, 1)
        mark(c, "0 1 C-43 -18 -23 -55 -4 -75 Q8 -88 9 -111 "
             "C17 -84 38 -58 16 -22 Q7 -6 0 1",
             tint(0,0,6,-107,0xb2aeac,0x545052,0x231f24,0x444045), a=strength)
        hair(c,(1,-2,-27,-36,14,-75,9,-111),W,2,2,strength*.27)
        hair(c,(-7,-3,-44,-29,2,-85,10,-105),K,3.6,2,strength*.54)
        hair(c,(17,-23,34,-61,13,-88,10,-106),K,1.55,2,strength*.34)


def _bloom(c, x, y, s, roll, cup, breeze, strength):
    with place(c, x, y, s, roll):
        hair(c, (5,11, 4,69, 63,121, 38,415), K, 6.4, 2, strength*.84)
        if s<1:
            hair(c, (49,224, 39,373, -77,658, -36,1180), K, 3.2, 2, strength*.63)
        hair(c, (4,2, 22,49, 1,35, 4,12), K, 6, 1, strength)
        mist(c, -3, -29, 135, 126, W, strength*.47)
        for j,(a,b,length) in enumerate(((-61,-34,.94),(8,-8,1.16),(74,28,1.09),
                                         (-133,-68,.92),(145,57,.95))):
            turn = a+(b-a)*cup+6*sin(breeze+j*2.3)
            _petal(c, 4*cos(j*2), -4*sin(j*2), length, turn,
                   .89+.2*cos(j+breeze), strength*(.81 if j!=4 else .99))
        for i in (-1,1):
            blade(c,0,1,i*5,-12,9*i,-29,6,K,strength*.87)
            orb(c,8*i,-25+3*i, 6,10,K,strength*.8)
        mist(c,0,-2,32,35,W,strength*.72)
        spray(c,31,-6,-4,42,46,61,3,W,strength*.81)


def _grass(c, n, layer):
    """Pan through the near tufts faster. Let the tips trail the passing wind."""
    rng = Random(784+layer)
    turn = phase(n, 412, 478)
    glide = (n-424)*(6+layer*6)
    reach = ease(n, 406+6*layer, (419,427,431,451)[layer])
    sink = ease(n,445,489)
    for j in range((16, 11, 7, 5)[layer]):
        x = (rng.uniform(0,2220)+glide)%2220-462
        y = 412+91*layer+rng.uniform(-18,56)+sink*(325+76*layer)
        scale = (.48+.39*layer)*rng.uniform(.62,1.19)
        for i in range(5):
            b = rng.uniform(-1,1)
            w = (4+layer*3.9+rng.random()*7)*scale
            d = rng.uniform(132,369)*scale*reach
            drift = 46*turn+31*sin(j+turn*6-i*.51)
            dx = d*b*1.04+drift
            sx = x+19*i
            rgb = W if layer==0 or (layer==1 and j%4==0) else K
            a = rng.uniform(44,128) if layer<2 else rng.uniform(169,254)
            tip = y-d*(1-.49*b*b)
            curve = (sx,y,sx+dx*.31,y-d*.56, sx+dx*.55,y-d*1.02,sx+dx,tip)
            hair(c,curve,rgb,w,2,a*reach)
            if layer>=2:
                hair(c,(sx+2,y,sx+dx*.31+2,y-d*.56,sx+dx*.55,y-d*1.02,
                        sx+dx,tip), W,1.2,1,43*reach)


def _rebirth(c,n):
    if n<442:
        grave(c,n)
        sheet(c, 0xe7e4e0, 255*ease(n,423,442))
    else:
        grad(c,[0xe7e4e0,0xedeae7,0xd8d4d4])
    wash(c, 23, 0x988f93, 32*ease(n,408,431))
    _grass(c,n,0)
    if n>408:
        mist(c, 534, 586, 943, 271, W, 221*ease(n,408,428))
        _grass(c,n,1)
        mist(c, 686, 526, 894, 157, W, 191*ease(n,408,425))
    if n>=417:
        # The first group passes the camera, clearing the next, larger flower.
        u = phase(n,417,456)
        for i,(dx,dy,roll) in enumerate(((0,0,-44),(-166,143,-64),(109,29,-18),(-78,78,11))):
            x = 140+1515*u+dx+36*sin(i+u*5)
            y = 702-557*sin(3.14*u**.74)**.92+dy
            _bloom(c,x,y,.52+.11*sin(i*4+u*2),roll,.38,u*6+i,201)
        _grass(c,n,2)
    if 435<=n<495:
        u = phase(n,435,491)
        x = 856-1710*(1-u)**3.78+111*u
        y = key(n,(435,471),(450,224),(454,186),(461,223),(473,319),(480,411),(494,814))
        _bloom(c,x,y,1.41+.08*sin(u*6),-21+21*u,ease(n,449,465),u*6,221)
        _grass(c,n,3)
    if n>=471:
        # Lift the first loose petals through the foreground. Travel continues
        # on the same diagonal into the leaves drawn over the next cut.
        for j,(x,y,a,s) in enumerate(((759,344,24,.95),(311,324,-22,.79),(1104,510,55,1.04),
                                      (133,-30,135,1.5),(-56,356,145,.78),(317,641,198,.88),
                                      (228,42,187,.53),(491,578,76,.63))):
            p = phase(n,470+j*1.35,510+j)
            if p:
                roll = a+224*p+56*sin(j+p*5.2)
                xx = x+373*p+127*sin(8*p+j)
                yy = y-256*p+115*sin(j*3.5+p*6)
                _petal(c, xx, yy, s*(.35+p*1.88),roll,.23+.81*abs(cos(6*p+j)),
                       189*ease(p,0,.25)*(1-ease(n,498,509)))
    if 470<n<502:
        u = phase(n,470,502)
        _petal(c, 547-393*u, 273-348*u+45*sin(6*u), 1.37*u+.3, -52-266*u,
               .58+.42*cos(8*u), 166*ease(n,470,477))
    if n>496:
        sheet(c,W,145*ease(n,496,516))
        mist(c, 640, 260, 550, 170, 0x605b59, 121*ease(n,496,514))


def draw(c,n):
    if n < 323:
        eddy(c,n)
    elif n < 406:
        grave(c,n)
    elif n < 510:
        _rebirth(c,n)
        if n>=502:
            from .battle import _gust
            _gust(c,n)
    elif n < 789:
        from .battle import combat
        combat(c,n)
    else:
        from .sha import disaster
        disaster(c,n)
