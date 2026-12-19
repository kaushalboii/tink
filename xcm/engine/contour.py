"""Pull an oblique, partly loaded nib along a character or scenery outline."""
from math import ceil, cos, hypot, sin, tau

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QLinearGradient, QPainterPath, QTransform


def _walk(poly, width):
    """Retain every corner. Subdivide long straights for the pressure changes."""
    x, y = poly[0].toTuple()
    points = [(x, y, 0.)]
    length = 0.
    for i in range(1, len(poly)):
        vertex = poly[i]
        u, v = vertex.toTuple()
        dx, dy = u-x, v-y
        distance = hypot(dx, dy)
        if distance < .0001:
            continue
        count = min(128, ceil(distance / (1.65*width)))
        for j in range(1, count):
            t = j/count
            points.append((x+t*dx, y+t*dy, length+t*distance))
        length += distance
        points.append((u, v, length))
        x, y = u, v
    return points


def _ribbon(points, width):
    length = points[-1][2]
    closed = points[0][:2] == points[-1][:2]
    if closed:
        points.pop()
    # Use brush travel, never frame number or the screen position. Whole
    # periods meet at a closed seam. Local tangent controls the nib angle.
    count = len(points)
    for i, (x, y, distance) in enumerate(points):
        a, b, _ = points[i-1 if i or closed else 0]
        u, v, _ = points[(i+1) % count if closed else min(i+1, count-1)]
        q = max(.0001, hypot(x-a, y-b))
        r = max(.0001, hypot(u-x, v-y))
        dx = (x-a)/q + (u-x)/r
        dy = (y-b)/q + (v-y)/r
        norm = hypot(dx, dy)
        if norm < .01:
            dx, dy, norm = (u-x)/r, (v-y)/r, 1
        dx, dy = dx/norm, dy/norm
        t = tau*distance/length
        load = .88 + .33*sin(2*t+.6) - .23*cos(5*t) + .09*sin(13*t)
        tilt = .74 + .55*(.87*dy+.49*dx)**2
        if not closed:
            load *= min(1, .34+distance/(width*2.6), .06+(length-distance)/(width*3.6))
        radius = width*.53*load*tilt
        split = .13*sin(17*t+.4) + .09*cos(31*t)
        yield x, y, -dy*radius, dx*radius, split


def _band(path, guide, left, right, closed):
    for side, reverse in ((left, False), (right, True)):
        for i, (x, y, dx, dy, split) in enumerate(reversed(guide) if reverse else guide):
            f = side + split
            if not i and (closed or not reverse):
                path.moveTo(x+dx*f, y+dy*f)
            else:
                path.lineTo(x+dx*f, y+dy*f)
        if closed:
            path.closeSubpath()
    if not closed:
        path.closeSubpath()


def stroke(painter, path, width, pigment):
    """Return False when a mark is too small or too pale to split safely."""
    if width <= 0 or not isinstance(pigment, QColor) or pigment.value() > 145 or pigment.alpha() < 90:
        return False
    bounds = path.controlPointRect()
    if max(bounds.width(), bounds.height()) < 4*width:
        return False
    # Tiny receding contours retain a single continuous hairline.
    scale = abs(painter.transform().determinant())**.5
    if width*scale < .8 or (path.elementCount() > 40 and width*scale < 7):
        return False
    heart, fringe, hairs = QPainterPath(), QPainterPath(), QPainterPath()
    for p in (heart, fringe, hairs):
        p.setFillRule(Qt.WindingFill)
    factor = min(8., max(1., 4/width))
    for poly in path.toSubpathPolygons(QTransform.fromScale(factor, factor)):
        points = _walk(poly, width*factor)
        if len(points) < 2:
            continue
        closed = points[0][:2] == points[-1][:2]
        guide = list(_ribbon(points, width*factor))
        _band(heart, guide, -.94, .86, closed)
        _band(fringe, guide, -1.42, 1.56, closed)
        if len(guide) > 10:
            _band(hairs, guide, 1.03, 1.24, closed)
            _band(hairs, guide[len(guide)//5:len(guide)*4//5], -1.47, -1.35, False)
    if heart.isEmpty():
        return False
    painter.save()
    painter.scale(1/factor, 1/factor)
    dye = QColor(pigment)
    alpha = pigment.alpha()
    dye.setAlpha(round(alpha*.16))
    painter.fillPath(fringe, dye)
    dye.setAlpha(round(alpha*.58))
    painter.fillPath(hairs, dye)
    # A pool, a dry rub, a second press and a fading return. Keep the tint
    # of the underlying wash visible even through the dry side of the line.
    ink = QLinearGradient(bounds.topLeft()*factor, bounds.bottomRight()*factor)
    for t, density in ((0,.84), (.16,1), (.34,.51), (.50,.91),
                       (.59,.98), (.76,.41), (.84,.63), (1,.96)):
        dye.setAlpha(round(alpha*density))
        ink.setColorAt(t, dye)
    painter.fillPath(heart, ink)
    painter.restore()
    return True
