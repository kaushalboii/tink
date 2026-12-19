"""Small drawing vocabulary. Coordinates are in the director's 1280 × 540 field."""
from contextlib import contextmanager
from functools import lru_cache
from math import sin, cos, pi
import random

from xcm.engine import canvas as sk

INK = 0x18151B
MILK = 0xFFFDFC


def ease(t):
    t = min(1., max(0., t))
    return t*t*(3-2*t)


def key(n, *keys):
    """Hold the end poses and ease into each intervening key."""
    for (a, left), (b, right) in zip(keys, keys[1:]):
        if n < b:
            return left + (right-left)*ease((n-a)/(b-a))
    return keys[-1][1]


@contextmanager
def place(c, x=0, y=0, scale=1, angle=0, flip=False):
    old = c.save()
    c.translate(x, y)
    if angle:
        c.rotate(angle)
    c.scale(-scale if flip else scale, scale)
    try:
        yield
    finally:
        c.restoreToCount(old)


def color(rgb, a=255):
    return (min(255, max(0, int(a))) << 24) | rgb


def paint(rgb, a=255, w=0):
    p = sk.Paint(AntiAlias=True)
    if isinstance(rgb, int):
        p.setColor(color(rgb, a))
    else:
        p.setShader(rgb)
        p.setAlpha(int(max(0, min(a, 255))))
    if w:
        p.pressure = True
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeJoin(sk.Paint.kRound_Join)
        p.setStrokeCap(sk.Paint.kRound_Cap)
    return p


def wash(a, b, *inks):
    return sk.GradientShader.MakeLinear([a, b], [color(i) for i in inks])


def glow(c, x, y, r, rgb, a=128):
    p = sk.GradientShader.MakeRadial((x,y), r, [color(rgb,a), color(rgb,a*.43),
                                                  color(rgb,0)], [0.,.48,1.])
    c.drawCircle(x, y, r, paint(p))


def dot(c, x, y, rx, ry, rgb=INK, a=255, w=0):
    c.drawOval(sk.Rect.MakeXYWH(x-rx, y-ry, rx*2, ry*2), paint(rgb,a,w))


def box(c, x, y, w, h, rgb=INK, a=255):
    c.drawRect(sk.Rect.MakeXYWH(x,y,w,h), paint(rgb,a))


def line(c, x, y, u, v, w=1, rgb=INK, a=255):
    c.drawLine(x, y, u, v, paint(rgb,a,w))


@lru_cache(maxsize=1024)
def path(s):
    """Each slash separates a line, quadratic or cubic segment."""
    seg = [list(map(float, v.split())) for v in s.split('/')]
    p = sk.Path().moveTo(*seg[0])
    for part in seg[1:]:
        {2:p.lineTo, 4:p.quadTo, 6:p.cubicTo}[len(part)](*part)
    return p


def draw(c, s, rgb=INK, w=0, a=255, edge=INK):
    p = path(s) if isinstance(s, str) else s
    if rgb is not None:
        c.drawPath(p, paint(rgb,a))
    if w:
        c.drawPath(p, paint(edge,a,w))


def twig(c, points, width, rgb, seed, a=220, dry=7):
    """Bundle of tapered hairs with broken secondary strokes."""
    rng = random.Random(seed)
    total = len(points)-1
    for j, ((x,y),(u,v)) in enumerate(zip(points, points[1:])):
        dx,dy=u-x,v-y
        k=width/max(.01,(dx*dx+dy*dy)**.5)
        nx,ny=-dy*k,dx*k
        p,q=(total-j)/total,(total-j-1)/total
        def pt(t, d):
            f=(p*(1-t)+q*t)*d
            return x+t*dx+nx*f,y+t*dy+ny*f
        hull = [pt(0,-.45),pt(.36,-.56),pt(1,-.39),pt(1,.5),pt(.63,.5),pt(0,.43)]
        c.drawPath(sk.Path().addPoly(hull,True),paint(rgb,a))
        for _ in range(dry):
            f=rng.uniform(-.69,.69)
            line(c,*pt(rng.uniform(-.05,.2),f),*pt(rng.uniform(.54,1.04),f+.04),
                 max(.32,width*p*rng.uniform(.01,.075)),rgb if abs(f)>.35 else MILK,
                 a*rng.uniform(.08,.45))


def bloom(c, x, y, r, rgb, seed, a=64):
    rng = random.Random(seed)
    for k in range(5):
        cloud = []
        for j in range(28):
            angle=j*pi/14
            reach=r*(1-.135*k)*rng.uniform(.67,1.3)
            cloud.append((x+cos(angle)*reach,y+sin(angle)*reach))
        c.drawPath(sk.Path().addPoly(cloud,True),paint(rgb,a*.15))
    glow(c,x,y,r*1.6,rgb,a*.65)
