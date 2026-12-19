"""Small vocabulary for animating outlined ink shapes in the Nian scenes."""
import re
from functools import lru_cache
from math import sin, cos, hypot

from xcm.engine import canvas as sk

K = 0x100D14
W = 0xFFFEFC
RED = 0xCB3941
GOLD = 0xFFD587


def mix(a, b, t):
    return sum(round((a >> k & 255) * (1-t) + (b >> k & 255)*t) << k for k in (16, 8, 0))


def argb(color, alpha=255):
    return (max(0, min(255, int(alpha))) << 24) | color


def wash(x, y, x1, y1, *colors):
    return sk.GradientShader.MakeLinear([(x, y), (x1, y1)], [argb(v) for v in colors])


def brush(color, alpha=255, w=0):
    p = sk.Paint(AntiAlias=True)
    if isinstance(color, int):
        p.setColor(argb(color, alpha))
    else:
        p.setShader(color)
        p.setAlpha(max(0, min(int(alpha), 255)))
    if w:
        p.pressure = True
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeCap(sk.Paint.kRound_Cap)
        p.setStrokeJoin(sk.Paint.kRound_Join)
    return p


@lru_cache(maxsize=900)
def path(spec):
    """A compact absolute pen notation. First pair moves, bare pairs draw lines."""
    items = iter(re.findall(r"[MCQZ]|-?\d+(?:\.\d+)?", spec))
    p = sk.Path()
    p.moveTo(float(next(items)), float(next(items)))
    for value in items:
        if value == 'Z':
            p.close()
        elif value == 'C':
            p.cubicTo(*(float(next(items)) for _ in range(6)))
        elif value == 'Q':
            p.quadTo(*(float(next(items)) for _ in range(4)))
        elif value == 'M':
            p.moveTo(float(next(items)), float(next(items)))
        else:
            p.lineTo(float(value), float(next(items)))
    return p


def mark(c, spec, color=K, w=0, a=255):
    outline = path(spec) if isinstance(spec, str) else spec
    # Many brows, curls and folds are already silhouettes. Let the wash
    # show through the middle and catch a few loose hairs round the edge.
    if not w and isinstance(spec, str) and color == K and a > 0:
        bounds = outline.value.controlPointRect()
        span = max(bounds.width(), bounds.height())
        if span > 18:
            load = sk.GradientShader.MakeLinear(
                [bounds.topLeft().toTuple(), bounds.bottomRight().toTuple()],
                [argb(K, a*f) for f in (.98, .81, 1, .90, .76, .97)])
            c.drawPath(outline, brush(load))
            c.drawPath(outline, brush(K, .66*a, min(3.1, span*.019)))
            return
    c.drawPath(outline, brush(color, a, w))


def shape(c, spec, color, w=3, edge=K, a=255):
    mark(c, spec, color, a=a)
    if w:
        mark(c, spec, edge, w, a)


def oval(c, x, y, rx, ry, color, a=255, w=0):
    c.drawOval(sk.Rect.MakeLTRB(x-rx, y-ry, x+rx, y+ry), brush(color, a, w))


def bloom(c, x, y, r, color, a=180):
    p = brush(sk.GradientShader.MakeRadial(
        (x, y), r, [argb(color, a), argb(color, a*.43), argb(color, 0)], [0, .36, 1]))
    c.drawCircle(x, y, r, p)


def hair(c, knots, color, width, dry=0, a=255):
    """Calligraphic cubic. Split the tip into independent, tapering hairs."""
    x, y, u, v, j, k, m, n = knots
    def normal(dx, dy, r):
        length = r*width/max(hypot(dx,dy),1)
        return -dy*length, dx*length

    ax, ay = normal(u-x, v-y, .36)
    bx, by = normal(j-x, k-y, .74)
    gx, gy = normal(m-u, n-v, .27)
    def band(p, left, right):
        p.moveTo(x+ax*left, y+ay*left)
        p.cubicTo(u+bx*left, v+by*left, j+gx*left, k+gy*left, m, n)
        p.cubicTo(j+gx*right, k+gy*right, u+bx*right, v+by*right,
                  x+ax*right, y+ay*right).close()

    strokes = sk.Path()
    if dry and isinstance(color, int) and max(color >> 16, color >> 8 & 255, color & 255) < 126:
        # Keep a continuous backbone. Tufts share the root and splay
        # independently, exposing narrow strips of the underlying wash.
        def tuft(heel, belly, tip, weight):
            strokes.moveTo(x+ax*heel, y+ay*heel)
            strokes.cubicTo(u+bx*(belly-weight), v+by*(belly-weight),
                            j+gx*(tip-weight), k+gy*(tip-weight), m, n)
            strokes.cubicTo(j+gx*(tip+weight), k+gy*(tip+weight),
                            u+bx*(belly+weight), v+by*(belly+weight),
                            x+ax*heel, y+ay*heel)

        band(strokes, -.72, .82)
        tuft(-.82, -.88, -1.11, .13)
        tuft(.58, .98, 1.28, .10)
        if dry > 1:
            tuft(-.99, -1.18, -.61, .047)
            tuft(.94, 1.27, .46, .045)
        if hypot(m-x, n-y) > width:
            dye = sk.GradientShader.MakeLinear([(x,y),(m,n)],
                    [argb(color, a*f) for f in (.62, .98, .94, .67, .87, .38)])
            c.drawPath(strokes, brush(dye))
        else:
            c.drawPath(strokes, brush(color, a))
        return
    band(strokes, -1, 1)
    for i in range(min(2,dry)):
        h = (-1 if i%2 else 1)*(1.055+.012*sin(width))
        band(strokes, h-.012, h+.019)
    c.drawPath(strokes, brush(color, a))
