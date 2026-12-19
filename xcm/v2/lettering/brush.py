"""Build brush marks by dragging an angled, pressure-sensitive nib."""

from functools import lru_cache
from math import cos, hypot, sin, pi
from random import Random

from xcm.engine import canvas as sk
from .han import CHINESE
from . import running


@lru_cache(maxsize=256)
def hanzi(letter, headline=False):
    """Return a black silhouette in a 10-unit em, with its center at the origin."""
    strokes = CHINESE[letter]
    rng = Random(ord(letter))
    weight = 1.14 if headline else min(.91, 1.10 - .041 * len(strokes))
    weight = max(weight, .55)
    result = sk.Path()
    for line in strokes:
        pts = [(x - 4.52 + (.12 * (4.5 - y)) + rng.uniform(-.09, .09),
                y - 4.5 + rng.uniform(-.11, .11)) for x, y in line]
        for i, ((x, y), (tx, ty)) in enumerate(zip(pts, pts[1:])):
            dx = tx - x
            dy = ty - y
            length = hypot(dx, dy)
            if length < .01:
                continue
            bow = min(.23, .029 * length) * (1 if dx > 0 else -1)
            if dy > 0 and dx < -1:
                bow = -.23
            down = abs(dy) > abs(dx)
            tip = dx < 0 or (dy > 5 and abs(dx) < 1 and i == len(pts) - 2)
            pressure = weight * (.58 if down else .50)
            if headline:
                pressure *= 1.32
            pressure *= rng.uniform(.93, 1.12)
            if i == 0:
                start = pressure * .73
                result.addCircle(x, y, start)
            else:
                start = pressure
            end = pressure * (.08 if tip else 1.22)
            if i < len(pts) - 2:
                end = pressure
            result.addCircle(tx, ty, end)
            lead, trail = [], []
            for j in range(11):
                t = j / 10
                h = sin(t * pi)
                w = start * (1 - t) + end * t
                w += pressure * h * ((.04 if not tip else .52) + .13 * cos(5 * t))
                a = x + dx * t - dy * bow * h / length
                b = y + dy * t + dx * bow * h / length
                u = -dy * w / length
                v = dx * w / length
                lead.append((a + u, b + v))
                trail.append((a - u, b - v))
            result.addPoly(trail + lead[::-1], True)
    return result


def chinese(text, size):
    """Spaced brush lettering, optically centered."""
    # Keep the original display lettering for the title and seal. Switch
    # dialogue a whole line at a time so adjacent characters share one hand.
    if all(ch == " " or ch in running.SCRIPT for ch in text):
        return running.line(text, size)
    width = size * sum(.5 if ch == " " else 1.0 for ch in text)
    x = (size - width) / 2
    path = sk.Path()
    for i, ch in enumerate(text):
        if ch != " ":
            r = Random(ord(ch) * 97 + i)
            m = sk.Matrix.Translate(x, r.uniform(-.8, .8))
            m.preRotate(r.uniform(-2.5, .5))
            m.preScale(size / 11.9, size / 12.9)
            path.addPath(hanzi(ch), m)
        x += size * (.5 if ch == " " else 1)
    return path
