"""Caption brush. Each stroke is an angle and a series of (x, y, pressure) knots.

The writing square is 100 units. Pressure specifies the breadth in these units.
Turn the brush at a corner by bunching knots together. A light last knot
lifts the brush, a heavy one leaves a blunt, loaded edge.
"""

from functools import lru_cache
from math import ceil, cos, hypot, pi, radians, sin

import cv2 as cv
import numpy as np
from xcm.engine import canvas as sk
from .script import SCRIPT, SPACING


def _curve(knots):
    """Pass through pressure keys. Limit tangents beside short pauses."""
    for i, (a, b) in enumerate(zip(knots, knots[1:])):
        before = knots[max(0, i-1)]
        after = knots[min(i+2, len(knots)-1)]
        length = hypot(a[0]-b[0], a[1]-b[1])
        s = min(.46, length / max(1, hypot(b[0]-before[0], b[1]-before[1])))
        e = min(.46, length / max(1, hypot(after[0]-a[0], after[1]-a[1])))
        steps = max(3, ceil(length / 4))
        for j in range(steps):
            t = j/steps
            u = 1-t
            f = t*t*(1+2*u)
            x,y = (a[k]*(1-f)+b[k]*f + t*u*(u*s*(b[k]-before[k])-t*e*(after[k]-a[k]))
                   for k in (0,1))
            yield x,y,a[2]*(1-f)+b[2]*f
    yield knots[-1]


# The heel is broader than the toe. The asymmetry reads on a long release.
_NIB = tuple((cos(i*pi/6), sin(i*pi/6)*(.73-.16*cos(i*pi/6))) for i in range(12))


def _stroke(path, angle, knots):
    points = list(_curve(knots))
    previous = None
    for i,(x,y,pressure) in enumerate(points):
        t = i/(len(points)-1)
        # The tuft twists as it unweights. Leave a slight ridge on re-entry.
        theta = radians(angle + 34*t - 19*sin(pi*t))
        pressure *= 1 + .055*sin(4*pi*t + angle) - .057*sin(pi*t)**2
        a,b = cos(theta)*pressure*.05,sin(theta)*pressure*.05
        nib = [(x*.1-5+a*u-b*v,y*.1-5+b*u+a*v) for u,v in _NIB]
        if previous is not None:
            # Enclose both prints. Consistent winding preserves the ink where
            # a hook doubles back or two strokes cross.
            hull = cv.convexHull(np.asarray(previous+nib, np.float32))
            path.addPoly(hull.reshape(-1,2).tolist(), True)
        previous = nib


@lru_cache(maxsize=192)
def letter(ch):
    result = sk.Path()
    for angle,*knots in SCRIPT[ch]:
        _stroke(result, angle, knots)
    return result


def line(text, size):
    """Advance the next character only after placing the current ink box."""
    widths = [size*(.5 if ch == " " else SPACING[ch][0]) for ch in text]
    x = -sum(widths)/2
    result = sk.Path()
    for ch,width in zip(text,widths):
        if ch != " ":
            _,offset,angle = SPACING[ch]
            m = sk.Matrix.Translate(x+width/2, size*offset/116)
            m.preRotate(angle)
            m.preScale(size/11.6,size/11.6)
            result.addPath(letter(ch), m)
        x += width
    return result
