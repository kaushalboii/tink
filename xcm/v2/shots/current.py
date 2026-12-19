"""Material curves for the two currents at the head of the scroll."""
from math import cos, sin, pi
from random import Random

from .reed import (K, W, at, blade, drag, ease, fill, line, loaded, mist, orb,
                   phase, sheet, spray, wash)


def _scroll(c, n):
    ink = 213*(1-ease(n, 153, 208))
    if not ink:
        return
    rng = Random(17)
    for side in (-1, 1):
        at(c, 605+side*(468+1.8*(n-125)), 180, side, -8*side, 1)
        for row in range(3):
            for col in range(6):
                x = col*34+5*sin(row*1.5+col)
                y = 38+row*55+2*cos(col)+rng.uniform(-3, 3)
                orb(c, x, y, 6, 7, K, ink)
                blade(c, x+6, y+5, x-12, y+15, x+6, y+39, 19, K, ink)
                line(c, [(x-10, y+22), (x+1, y+19), (x+11, y+3)], 3, K, ink)
        for j in range(9):
            x, y = rng.uniform(-50, 240), rng.choice([-92, -42, 245, 322])
            line(c, [(x+.62*i*sin(.54*i), y+.62*i*cos(.54*i))
                     for i in range(47)], 4, K, ink)
        for j in range(12):
            blade(c, -97, 227+4*j, -18, 147+10*j, 89, 218+4*j, 4, K, ink)
        c.restore()


def _plumes(c, n):
    """The two slack ends fold back on themselves in the slower outer flow."""
    t = (n-140)*.013
    for side in (-1, 1):
        at(c, 613, 250, side, 5*sin(t+side), side)
        k = ease(n, 160, 290)
        for j in range(19):
            off = j/18
            pts = []
            for i in range(144):
                u = i/143
                a = u*(14+side*2)+1.1*t+side*4+off*1.25
                x = 218+u*(539-374*k)+66*cos(a+off)+47*sin(1.9*a+t)+21*sin(3.3*a-t)
                y = 52+130*sin(1.7*t+side*.9-u*4)+71*sin(a*1.55+off)
                y += 38*cos(a*2.8+t+off*2)+28*u*sin(4*a+off)-118*off
                # Fold a filmy edge twice, in two counter-rotating eddies.
                for cx,cy,spin in ((385,24+68*sin(t+side),3), (544,-77,-3.5)):
                    dx, dy = x-cx, y-cy
                    rot = spin/(1+(dx*dx+dy*dy)/11900)
                    x = cx+dx*cos(rot)-dy*sin(rot)
                    y = cy+dy*cos(rot)+dx*sin(rot)
                x += 13*sin(y*.031+t)+6*sin(y*.081-.3*t)+2.8*sin(y*.17-t)
                y += 11*sin(.026*x-t*1.36)+5*cos(.06*x+t)
                # Draw the slack end back around the lip. As the speed falls
                # the suspended pigment spreads out along the tangent.
                turn = 1.45*(u-.44)+.5*sin(off*2.4+u*4+t)
                near = 320+39*off+22*cos(a*2)+78*cos(4*u+.4*t)
                x = (1-k)*x+k*near*cos(turn)
                y = (1-k)*y+k*(near*sin(turn)-66)
                w = (4+33*(.5+.5*cos(a))**2)*sin(pi*u)**.65
                pts.append((x, y, w))
            loaded(c, pts, K, (9+19*(j%5==0))*(1-.51*k), j, 1)
            line(c, [(x,y) for x,y,_ in pts], .72+(j%6==0)*1.8, K, 49*(1-.68*k))
        # A few heavy tributaries run under the filmy ends. Their narrow
        # crests collect pigment as they fold over and turn back to the lip.
        for j in range(4):
            pts=[]
            for i in range(72):
                u=i/71
                bend=8*u+side*2.1+.61*j-1.8*t
                x=297+(401-296*k)*u+73*sin(bend)+33*sin(2*bend)
                y=side*78-36*j+91*sin(6*u+.29*j+t)+32*cos(bend*2)
                y+=17*sin(3*bend+u)+7*cos(29*u+t)
                w=(7+32*sin(bend+.36*j)**4)*sin(pi*u)**.68
                pts.append((x,y,w))
            drag(c,pts,K,(112 if j==2 else 35)*(1-.89*k),202+side*7+j)
        for j in range(5):
            blade(c, 255, -53+12*j, 584, -172+73*sin(j+t),
                  708, -33+33*j, 1+j*.42, K, 79*(1-k))
        spray(c, 71+side, 420-105*k, -132+88*sin(t), 152, 141, 138, 7, K, 180)
        c.restore()


def current(n):
    """Return the ink well radius, swirl phase and the fraction drawn into the S."""
    p = phase(n, 124, 338)
    radius = 96+211*p+5*sin(pi*p)
    angle = -1.53+2.55*phase(n, 182, 335)+.0037*min(0, n-182)
    angle -= .32*(1-ease(n, 188, 245))
    caught = ease(n, 137, 266)
    return radius, angle, caught


def _spiral(c, n, radius, caught):
    # The head orbits much faster than the dragging end. The same strokes
    # tighten to form the irregular outer lip as the central channel opens.
    t = (n-148)*.018
    for j in range(25):
        i = j-10
        loose = (1-caught)
        length = (9.6-4*caught)*(1+.08*sin(i*6.1))
        pts = []
        for k in range(209):
            u = k/208
            a = 2.24+.19*t+length*u+i*.045+.43*sin(i*1.58)
            r = radius + (355*(1-u)**2.85-146*u)*loose
            r += (42-62*u)*caught + i*(3.5+4*loose)
            r += (2+4*(1-u))*sin(3*a-t+i*.15)+2*sin(9*a-.6*t+i*.4)
            r += (1-u)**4*((17*cos(15*a+i*.3)+42*sin(6*a-t))*(1-.75*caught))
            r = max(r, 7)
            w = 3+21*(.5+.5*sin(2*a+i*.21-t))**2
            w *= sin(pi*u)**.63*(1+.39*sin(i*3.5))
            pts.append((r*cos(a), r*sin(a), w))
        thick = j in (4, 9, 11, 17)
        if thick:
            drag(c,pts,K,248 if j!=17 else 138,j)
        else:
            loaded(c,pts,K,16,j,1)
        line(c, [(x,y) for x,y,w in pts], .68, K, 82)
    # Pull a second tongue of ink along the open bottom of the spiral.
    for j in range(9):
        pts = []
        for k in range(132):
            p = k/131
            a = .52+.31*t+6*p+.02*j
            q = radius + (265-472*p+63*p*p)*(1-caught)+23+3*j
            q += 8*sin(5*a-t+j*.14)+29*(1-p)**3*sin(11*a-2*t)
            w = (7+7*cos(4*a+t+j*.16))*sin(pi*p)**.52
            pts.append((q*cos(a), q*sin(a), w))
        loaded(c, pts, K, (102 if j in (3, 4, 6) else 32)*(1-.6*caught), j, 2)
    # The broken rim trails the rotation and absorbs the outer ends.
    for j in range(8):
        pts = []
        for i in range(66):
            u = i/65
            a = 2.9+.26*t+.44*j+2.8*u
            r = radius+54-6*j+31*(1-caught)+7*sin(7*a-t+j*.2)
            r += (16-13*caught)*cos(3*a+.4*t)+3*cos(18*a-2*t)
            pts.append((r*cos(a), r*sin(a), (6+7*sin(a*7+j)**2)*sin(pi*u)))
        loaded(c, pts, K if j%3 else W, 153 if j in (1,4,7) else 55, 75+j, 3)


def _channel(c, n, radius, angle):
    """Wind both banks of a stream around two moving centres of curvature.

    A half-circle of radius R/2 about (+R/2,0) has polar angle acos(r/R).
    Travel from one bank through the origin and out on the opposite bank.
    Near the rim the open spiral persists after the pool has settled.
    """
    t = (n-177)*.042
    clear = ease(n, 165, 222)
    open_water = ease(n, 164, 284)
    bloom = ease(n,160,183)*(1-ease(n,204,240))
    r = radius*(.66+.279*open_water-.041*bloom)
    at(c, 0, 0, 1, angle*180/pi)
    mist(c, 0, 0, r*1.35, r*1.3, K, 250*ease(n, 122, 171))

    def bank(v, f):
        # v runs from -1 to 1. Vary the offset normal to the stream so
        # narrow veins of ink travel around the lobes without crossing.
        side = 1 if v>=0 else -1
        p = abs(v)
        a = pi*(1-p)
        drift = (.36+.15*sin(7*p-t))*(1-clear)
        a += drift*sin(pi*p)
        d = f*(1-p**5)
        q = .5-side*d+.079*open_water*sin(pi*p)
        x, y = side*(.5+cos(a)*q), side*sin(a)*q
        twist = (1-clear)*(.58-2.17*abs(v)**1.6)
        twist += .021*sin(v*11-1.6*t+f*2)+.012*sin(v*21+t)+.10*v*v
        twist += bloom*(.044*sin(v*19+t)+.014*sin(v*51-1.4*t))
        return (r*(x*cos(twist)-y*sin(twist)), r*(x*sin(twist)+y*cos(twist)))

    # Dark pigment gathers before paper shows through. The first light is
    # a narrow crossing of the middle stream, still open at both ends.
    if n>142:
        for i in range(4):
            mist(c, 0, 0, r*(1.66-i*.14), r*(1.69-i*.14), K, 225*ease(n, 139, 177))
        path = [bank(i/74, 0) for i in range(-74, 75)]
        a = (1-clear)*(-1.59)+.10
        path += [(r*cos(a-i*pi/80), r*sin(a-i*pi/80)) for i in range(81)]
        fill(c, path, K, 252*ease(n, 144, 182))
    if n>170:
        pts = [bank(i/74, 0) for i in range(-74, 75)]
        width = .013+.99*ease(n, 178, 229)
        # A wash can only spread from the original stream. Its far edge
        # rolls out first on the right and lags on the left.
        for i in range(74, -75, -1):
            v = i/74
            x, y = pts[i+74]
            a = (.5-.5*v)*pi+(1-clear)*(-1.59)+.10
            g = min(1, width*(1-1.01*(1-clear)*sin(pi*v))+clear*.23)
            pts.append((x+(r*cos(a)-x)*g, y+(r*sin(a)-y)*g))
        fill(c, pts, 0xf8f6f3, 252*ease(n, 173, 200))

    for j in range(19):
        f = (j-5)*.021
        pts = []
        for k in range(-70, 71):
            v = k/70
            x,y = bank(v, f*(.88+.21*sin(v*10-t)+.1*cos(21*v+t)))
            w = (.013+.065*(.5+.5*cos(11*v-t+j*.52))**2)*r
            pts.append((x, y, w*(1-v*v)))
        col = K if j<5 or j%5==0 else W
        opacity = (32 if j<5 else 23)*ease(n, 141, 190)
        if j in (3,7,10,14):
            drag(c,pts,col,opacity+45*bloom,j+37)
        else:
            loaded(c,pts,col,opacity,j,1)

    for side in (-1, 1):
        # Pinch off the black droplet first, leaving the glint until later.
        u = ease(n, 175 if side<0 else 192, 213 if side<0 else 222)
        if u:
            size = radius*(.18 if side<0 else .129)*u**.66
            x = side*((.31+.17*ease(n,186,238)-.046*bloom)*r+3*sin(t*1.5))
            y = side*(2*cos(2*t)-9*(1-u))
            orb(c, x, y, size, size*1.11, W if side>0 else 0x040306)
    c.restore()


def eddy(c, n):
    sheet(c, 0xf6f3f0)
    wash(c, 7, 0xa9a29c, 27)
    _scroll(c, n)
    _plumes(c, n)
    r, angle, caught = current(n)
    at(c, 599+32*caught, 219+36*caught, 1.055, -25, .864)
    _spiral(c, n, r, caught)
    _channel(c,n,r,angle+.26*ease(n,158,192)*(1-ease(n,201,229)))
    # A few outer streamlines retain the lighter, diluted edge of the wash.
    for j in range(11):
        pts = []
        for i in range(92):
            u = i/91
            a = 1.63+.27*j+3.5*u+.013*n
            q = r+33+3*j+8*sin(4*a+n*.011)+3*sin(7*a+.1*j)
            pts.append((q*cos(a),q*sin(a),(13+6*cos(7*a+j))*sin(pi*u)))
        loaded(c,pts,W,55*caught,32+j,1)
    for i in range(9):
        a = i*2.21+.007*(n-180)
        q = r+61+29*sin(i*2.35)
        x,y = q*cos(a),q*sin(a)
        size = 8+8*sin(i*4+.027*n)
        spray(c, 13+i, x,y, 22,16,53,size*.64,K,171)
        blade(c, x-47*sin(a), y+47*cos(a), x+19*cos(a),y+19*sin(a),
              x+73*sin(a),y-73*cos(a),size,K,214)
    mist(c,0,0,236,224,K,93*(1-ease(n,160,203)))
    c.restore()
    if n<180:
        sheet(c, 0x07040a, 249-249*phase(n, 100, 179)**1.44)
    if n>315:
        sheet(c, W, 238*ease(n, 315, 354))
