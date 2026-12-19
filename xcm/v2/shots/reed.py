"""Small ink brush and atmospheric primitives used by the opening scroll."""
from functools import lru_cache
from math import sin, cos, pi
from random import Random

import cv2
import numpy as np
from xcm.engine import canvas as sk

K, W = 0x0c090f, 0xfdfbfa


def phase(n, a, b):
    return max(0, min(1, (n-a)/(b-a)))


def ease(n, a, b):
    u = phase(n, a, b)
    return u*u*(3-2*u)


def rgba(rgb, a=255):
    return (max(0, min(255, int(a))) << 24) | rgb


@lru_cache(2048)
def wet(rgb, a=255, w=0, pressure=True):
    p = sk.Paint(Color=rgba(rgb, a), AntiAlias=True)
    if w > 0:
        p.pressure = pressure
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeCap(sk.Paint.kRound_Cap)
        p.setStrokeJoin(sk.Paint.kRound_Join)
        p.setStrokeWidth(w)
    return p


def at(c, x, y, s=1, angle=0, sy=None):
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    c.scale(s, s if sy is None else sy)


def sheet(c, color, a=255):
    c.drawColor(rgba(color, a))


def orb(c, x, y, rx, ry, color=K, a=255, w=0):
    c.drawOval(sk.Rect.MakeLTRB(x-rx, y-ry, x+rx, y+ry), wet(color, a, w))


def mist(c, x, y, rx, ry, color=W, a=255):
    at(c, x, y, rx, 0, ry)
    p = sk.Paint(AntiAlias=True)
    p.setShader(sk.GradientShader.MakeRadial(
        (0, 0), 1, [rgba(color, a), rgba(color, int(a*.59)), rgba(color, 0)]))
    c.drawCircle(0, 0, 1, p)
    c.restore()


def line(c, points, w=1, col=K, a=255):
    c.drawPath(sk.Path().addPoly(points, False), wet(col, a, w))


def _filament(c, points, w, col, a):
    # The bundle already carries its pressure envelope. Each individual
    # split bristle lays down one narrow line inside it.
    c.drawPath(sk.Path().addPoly(points, False), wet(col, a, w, pressure=False))


def fill(c, points, col=K, a=255):
    c.drawPath(sk.Path().addPoly(points, True), wet(col, a))


def grad(c, stops, h=540):
    p = sk.Paint()
    p.setShader(sk.GradientShader.MakeLinear([(0, 0), (0, h)], [rgba(k) for k in stops]))
    c.drawPaint(p)


def shape(c, args, col=K, a=255, edge=0):
    """Flattened cubic chain. A negative edge draws just the centreline."""
    path = sk.Path().moveTo(*args[:2])
    for i in range(2, len(args)-5, 6):
        path.cubicTo(*args[i:i+6])
    c.drawPath(path, wet(col, a, -edge))
    if edge > 0:
        c.drawPath(path.close(), wet(K, a, edge))
    return path


def blade(c, x, y, mx, my, u, v, w, col=K, a=255):
    """A tapered, curved stroke with the largest pressure near the heel."""
    length = max(1, ((u-x)**2+(v-y)**2)**.5)
    dx, dy = (v-y)*w/length, (x-u)*w/length
    p = (sk.Path().moveTo(x, y).quadTo(mx+dx, my+dy, u, v)
         .quadTo(mx-dx, my-dy, x, y))
    c.drawPath(p, wet(col, a))


def spray(c, seed, x, y, rx, ry, count, r=4, color=K, a=180):
    rng = Random(seed)
    p = sk.Path()
    for i in range(count):
        f = rng.random()**4
        dx, dy = rng.gauss(0, rx), rng.gauss(0, ry)
        size = .4 + r*f/(1+abs(dx/rx)+abs(dy/ry))
        p.addCircle(x+dx, y+dy, size)
    c.drawPath(p, wet(color, a))


def loaded(c, knots, col=K, a=240, seed=1, dry=9):
    """Knots carry x, y and the local ink radius. Offset split bristles
    along the curve's normal, keeping their ink breaks in material space.
    """
    normal = []
    rng = Random(seed)
    for i, (x, y, r) in enumerate(knots):
        dx = knots[min(len(knots)-1, i+1)][0]-knots[max(i-1, 0)][0]
        dy = knots[min(len(knots)-1, i+1)][1]-knots[max(i-1, 0)][1]
        k = r/max(.001, (dx*dx+dy*dy)**.5)
        normal.append((x, y, -dy*k, dx*k))

    def fibre(p, seq):
        return [(x+dx*f, y+dy*f) for x, y, dx, dy in seq
                for f in (p+rng.uniform(-.065, .065),)]

    fill(c, fibre(.87, normal)+fibre(-.87, normal[::-1]), col, a)
    for j in range(dry):
        start, end = rng.randint(0, len(knots)//3), rng.randint(2*len(knots)//3, len(knots))
        shift = (-1 if j%2 else 1)*rng.uniform(.71, 1.26)
        _filament(c, fibre(shift, normal[start:end]), rng.uniform(.5, 3), col,
                  int(a*rng.uniform(.18, .91)))


def drag(c, knots, col, a, seed):
    """Pull a drying brush along a stroke with a changing half-width.

    Keep the wet heart narrow. Tufts part company as the pressure falls.
    Short, torn filaments and small pools share the motion of the guide.
    """
    if a < 1:
        return
    rng = Random(seed)
    guide = []
    last = len(knots)-1
    for i, (x, y, r) in enumerate(knots):
        dx, dy, _ = knots[min(i+1,last)]
        u, v, _ = knots[max(0,i-1)]
        dx, dy = dx-u, dy-v
        scale = max(.01, (dx*dx+dy*dy)**.5)
        guide.append((x,y,-dy/scale,dx/scale,r))
    for band, (side, width, opacity) in enumerate(((0,.51,.94), (-.48,.26,.67),
                                                     (.51,.24,.78), (.15,.6,.32))):
        left, right = [], []
        for i,(x,y,nx,ny,r) in enumerate(guide):
            centre = r*(side+.061*sin(i*.37+band+seed))
            spread = width*r*(rng.uniform(.86,1.1)+.089*sin(.65*i+band))
            left.append((x+nx*(centre-spread),y+ny*(centre-spread)))
            right.append((x+nx*(centre+spread),y+ny*(centre+spread)))
        fill(c, left+right[::-1], col, a*opacity)
    for j in range(24):
        start = rng.randrange(last-2)
        end = min(last, start+rng.randrange(5, max(6,last//2)))
        side = (1 if j%2 else -1)*rng.uniform(.71,1.22)
        _filament(c, [(x+nx*d,y+ny*d) for x,y,nx,ny,r in guide[start:end+1]
                      for d in (r*(side+rng.uniform(-.024,.024)),)],
                  rng.uniform(.47,2.45), col, a*rng.uniform(.28,.84))
    dots = sk.Path()
    for j in range(last*2):
        x,y,nx,ny,r = rng.choice(guide)
        d = (1 if j%2 else -1)*r*rng.uniform(.68,1.46)
        slide = rng.uniform(-4,4)
        dots.addCircle(x+nx*d-ny*slide,y+ny*d+nx*slide,
                       .26+min(2.1,.12*r)*rng.random()**2)
    c.drawPath(dots,wet(col,a*.72))


def sweep(c, curve, width, col, a, seed):
    """Load a cubic at the heel, then flick out to a point."""
    x,y,u,v,s,t,h,k = curve
    knots = []
    for j in range(49):
        p = j/48
        q = 1-p
        r = width*(.33+.67*sin(pi*p)**.54)*q**.48
        knots.append((x*q**3+3*u*q*q*p+3*s*q*p*p+h*p**3,
                      y*q**3+3*v*q*q*p+3*t*q*p*p+k*p**3, r))
    drag(c, knots, col, a, seed)


@lru_cache(5)
def cloud(seed, color):
    """Pigment granulation inside a drifting bank of broken cloud."""
    rng = np.random.default_rng(seed)
    h, w = 440, 736
    layer = np.zeros((h, w), 'f')
    for cell, gain in ((95, .6), (49, .32), (23, .19), (12, .099), (5, .064), (2, .05), (1, .034)):
        knots = rng.standard_normal((h//cell, w//cell), dtype='f')
        layer += gain*cv2.resize(knots, (w,h), interpolation=cv2.INTER_CUBIC)
    a = np.clip(.49+.41*layer, 0, 1)
    a *= np.minimum(1, 10*np.sin(np.linspace(0, pi, w)))[None, :]
    a *= np.minimum(1, 7*np.sin(np.linspace(0, pi, h)))[:, None]
    rgba8 = np.empty((h,w,4), 'uint8')
    rgba8[:,:,:3] = (color>>16, (color>>8)&255, color&255)
    rgba8[:,:,3] = a*255
    return sk.Image.fromarray(rgba8, colorType=sk.kRGBA_8888_ColorType,
                              alphaType=sk.kUnpremul_AlphaType, copy=True)


def wash(c, seed, color, opacity, x=-250, y=-120, w=1780, h=900):
    c.drawImageRect(cloud(seed, color), sk.Rect.MakeXYWH(x,y,w,h),
                    None, sk.Paint(Alphaf=opacity/255))
