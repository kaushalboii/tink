"""A dry, split brush for Nian's hair. Guides have one or two cubic arcs."""
from math import hypot, sin

from xcm.engine.canvas import Path
from .strokes import mark, mix, wash

INK = 0x08070C


def _guide(points, width):
    """Offset the two rails along normals. Share one normal across the join."""
    if len(points) == 8:
        pressure = (.43, 1.41, .47, 0)
    else:
        pressure = (.39, 1.13, .95, .82, .77, .33, 0)
    out = []
    for i, load in enumerate(pressure):
        j = 2*i
        a = max(0, j-2)
        b = min(len(points)-2, j+2)
        dx, dy = points[b]-points[a], points[b+1]-points[a+1]
        r = width * load / max(1, hypot(dx, dy))
        out.append((points[j], points[j+1], -dy*r, dx*r))
    return out


def lock(c, points, width, phase, gleam=.65, *, ink=INK, light=0xCDC4CA, loose=1,
         bleed=0):
    """Split the tip while the broad reflection breaks into dry parallel hairs."""
    if width < .03:
        return
    guide = _guide(points, width)
    x, y = points[:2]
    end_x, end_y = points[-2:]
    sway = .08*sin(phase)
    spread = min(21, width*.28)*loose
    # Scatter at the tip never reaches the part.
    def trace(path, start, band, spread_x, spread_y, reverse):
        controls = []
        for i, (a, b, dx, dy) in enumerate(guide):
            ratio = i/(len(guide)-1)
            pressure = start + band*(1-abs(2*ratio-1)**2)
            controls.append((a+pressure*dx+ratio**3*spread_x,
                             b+pressure*dy+ratio**3*spread_y))
        if reverse:
            controls.reverse()
        else:
            path.moveTo(*controls[0])
        for i in range(1,len(controls),3):
            path.cubicTo(*controls[i], *controls[i+1], *controls[i+2])

    def bristle(path, d, weight, shift=0, lift=0):
        trace(path, d, sway-weight, shift, lift, False)
        trace(path, d, sway+weight, shift, lift, True)
        path.close()

    def band(d, size, color, opacity):
        line = Path()
        bristle(line, d, size)
        mark(c, line, color, a=opacity)

    if bleed:
        # At the nape a wet underpaint wicks along the lock. The dry tip and
        # individual hairs stay dark, even where the centre has lost pigment.
        body = wash(x,y,end_x,end_y,ink,mix(ink,light,bleed*.41),
                    mix(ink,light,bleed),ink)
        band(0,.67,body,234)
        band(.48,.135,ink,187)
    else:
        band(0,.61,ink,249)
    # Keep a small light on the crest. It fades into the black root and point.
    if gleam:
        shift = .21*sin(phase*.63)
        colours = (ink,mix(ink,light,.12),light,ink) if bleed else (ink,light,ink,light,ink)
        sheen = wash(x+(end_x-x)*shift, y+(end_y-y)*shift,end_x,end_y,*colours)
        band(-.145, .36, sheen, 204*gleam)
        band(-.19, .117, sheen, 233*gleam)
        band(.014, .045, ink, 173)
    dark, highlights = Path(), Path()
    for i in range(13):
        v = sin(phase*.46+i*7.21)
        d = (-.66+.108*i)+.039*v
        bright = i in (1, 3, 5, 6, 9)
        bristle(highlights if bright else dark, d, (.52+.69*abs(v))/max(13,width),
                spread*sin(phase+i*2.1), spread*v)
    mark(c, dark, ink, a=181)
    mark(c, highlights, light, a=91*gleam)
