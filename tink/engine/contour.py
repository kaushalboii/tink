"""Pull an oblique, partly loaded nib along a path in local arc-length coordinates.

Because pressure and bristle separation depend strictly on distance traveled along
the path (never frame number or screen coordinates), strokes never shimmer when
animated or translated across the paper.
"""
from math import ceil, cos, hypot, sin, tau

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QLinearGradient, QPainterPath, QTransform


def _walk(poly, width):
    x, y = poly[0].toTuple()
    points = [(x, y, 0.0)]
    length = 0.0
    for i in range(1, len(poly)):
        u, v = poly[i].toTuple()
        dx, dy = u - x, v - y
        dist = hypot(dx, dy)
        if dist < 0.0001:
            continue
        count = min(128, ceil(dist / max(0.8, 1.55 * width)))
        for j in range(1, count):
            t = j / count
            points.append((x + t * dx, y + t * dy, length + t * dist))
        length += dist
        points.append((u, v, length))
        x, y = u, v
    return points


def _ribbon(points, width, dry=False):
    length = max(1e-4, points[-1][2])
    closed = points[0][:2] == points[-1][:2]
    if closed:
        points.pop()
    count = len(points)
    for i, (x, y, distance) in enumerate(points):
        a, b, _ = points[i - 1 if i or closed else 0]
        u, v, _ = points[(i + 1) % count if closed else min(i + 1, count - 1)]
        q = max(0.0001, hypot(x - a, y - b))
        r = max(0.0001, hypot(u - x, v - y))
        dx = (x - a) / q + (u - x) / r
        dy = (y - b) / q + (v - y) / r
        norm = hypot(dx, dy)
        if norm < 0.01:
            dx, dy, norm = (u - x) / r, (v - y) / r, 1.0
        dx, dy = dx / norm, dy / norm
        t = tau * distance / length
        load = 0.88 + 0.32 * sin(2 * t + 0.6) - 0.22 * cos(5 * t) + 0.09 * sin(13 * t)
        if dry:
            load *= 0.84 + 0.24 * cos(9 * t - 0.5)
        tilt = 0.74 + 0.54 * (0.87 * dy + 0.49 * dx) ** 2
        if not closed:
            load *= min(1.0, 0.32 + distance / (width * 2.5), 0.05 + (length - distance) / (width * 3.5))
        radius = width * 0.52 * load * tilt
        split = (0.19 if dry else 0.12) * sin(17 * t + 0.4) + (0.12 if dry else 0.08) * cos(31 * t)
        yield x, y, -dy * radius, dx * radius, split


def _band(path, guide, left, right, closed):
    for side, reverse in ((left, False), (right, True)):
        seq = reversed(guide) if reverse else guide
        for i, (x, y, dx, dy, split) in enumerate(seq):
            f = side + split
            if not i and (closed or not reverse):
                path.moveTo(x + dx * f, y + dy * f)
            else:
                path.lineTo(x + dx * f, y + dy * f)
        if closed:
            path.closeSubpath()
    if not closed:
        path.closeSubpath()


def stroke(painter, path, width, pigment, dry=False):
    """Return False when a mark is too thin or pale to split cleanly."""
    if width <= 0 or not isinstance(pigment, QColor) or pigment.alpha() < 80:
        return False
    if not dry and pigment.value() > 165:
        return False
    bounds = path.controlPointRect()
    if max(bounds.width(), bounds.height()) < 3.5 * width:
        return False
    scale = abs(painter.transform().determinant()) ** 0.5
    if width * scale < 0.85 or (path.elementCount() > 50 and width * scale < 6.5):
        return False

    heart, fringe, hairs = QPainterPath(), QPainterPath(), QPainterPath()
    for p in (heart, fringe, hairs):
        p.setFillRule(Qt.WindingFill)

    factor = min(8.0, max(1.0, 4.0 / width))
    for poly in path.toSubpathPolygons(QTransform.fromScale(factor, factor)):
        if len(poly) < 2:
            continue
        points = _walk(poly, width * factor)
        if len(points) < 2:
            continue
        closed = points[0][:2] == points[-1][:2]
        guide = list(_ribbon(points, width * factor, dry=dry))
        if dry:
            # Flying-white split bristles leave dry air channels between strands.
            _band(heart, guide, -0.96, -0.24, closed)
            _band(heart, guide, 0.08, 0.72, closed)
            _band(fringe, guide, -1.38, 1.48, closed)
            if len(guide) > 8:
                _band(hairs, guide, 0.92, 1.18, closed)
                _band(hairs, guide[len(guide) // 6 : len(guide) * 5 // 6], -1.42, -1.24, False)
        else:
            _band(heart, guide, -0.94, 0.86, closed)
            _band(fringe, guide, -1.42, 1.56, closed)
            if len(guide) > 10:
                _band(hairs, guide, 1.03, 1.24, closed)
                _band(hairs, guide[len(guide) // 5 : len(guide) * 4 // 5], -1.47, -1.35, False)

    if heart.isEmpty():
        return False

    painter.save()
    painter.scale(1.0 / factor, 1.0 / factor)
    dye = QColor(pigment)
    alpha = pigment.alpha()

    dye.setAlpha(round(alpha * (0.12 if dry else 0.16)))
    painter.fillPath(fringe, dye)
    dye.setAlpha(round(alpha * (0.50 if dry else 0.58)))
    painter.fillPath(hairs, dye)

    ink = QLinearGradient(bounds.topLeft() * factor, bounds.bottomRight() * factor)
    stops = (
        ((0, 0.78), (0.18, 0.95), (0.34, 0.28), (0.52, 0.86), (0.71, 0.22), (0.85, 0.58), (1, 0.88))
        if dry
        else ((0, 0.84), (0.16, 1.0), (0.34, 0.51), (0.50, 0.91), (0.59, 0.98), (0.76, 0.41), (0.84, 0.63), (1, 0.96))
    )
    for t, density in stops:
        dye.setAlpha(round(alpha * density))
        ink.setColorAt(t, dye)
    painter.fillPath(heart, ink)
    painter.restore()
    return True
