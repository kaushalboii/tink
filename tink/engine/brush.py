"""Shared drawing vocabulary for the 1280 x 540 director's field."""
from contextlib import contextmanager
from functools import lru_cache
from math import cos, pi, sin
import random

from . import canvas as sk

INK = 0x1A1513
SOOT = 0x0F0C0C
PAPER = 0xF7EFE0
VERMILION = 0xC83E2B
KUMKUM = 0xA82424
GOLD = 0xDDA23B
OCHRE = 0xC98A3E
INDIGO = 0x1F2D46
PEACOCK = 0x1D5C63
KURINJI = 0x5B4B9E
LOTUS = 0xD96D7D
LEAF = 0x3F5D3A


def ease(t: float) -> float:
    t = min(1.0, max(0.0, t))
    return t * t * (3.0 - 2.0 * t)


def ease_out(t: float) -> float:
    t = min(1.0, max(0.0, t))
    return 1.0 - (1.0 - t) ** 3


def phase(n: float, start: float, end: float) -> float:
    if end <= start:
        return 1.0 if n >= end else 0.0
    return ease((n - start) / (end - start))


def key(n: float, *keys):
    """Hold end poses and smoothstep between irregular frame cues."""
    if n <= keys[0][0]:
        return keys[0][1]
    for (a, left), (b, right) in zip(keys, keys[1:]):
        if n < b:
            return left + (right - left) * ease((n - a) / (b - a))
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


def color(rgb: int, a: float = 255) -> int:
    return (min(255, max(0, int(round(a)))) << 24) | (rgb & 0xFFFFFF)


def blend(c1: int, c2: int, t: float) -> int:
    t = min(1.0, max(0.0, t))
    r = round(((c1 >> 16) & 255) * (1 - t) + ((c2 >> 16) & 255) * t)
    g = round(((c1 >> 8) & 255) * (1 - t) + ((c2 >> 8) & 255) * t)
    b = round((c1 & 255) * (1 - t) + (c2 & 255) * t)
    return (r << 16) | (g << 8) | b


def paint(rgb, a: float = 255, w: float = 0, pressure: bool = True, dry: bool = False):
    p = sk.Paint(AntiAlias=True)
    if isinstance(rgb, int):
        p.setColor(color(rgb, a))
    else:
        p.setShader(rgb)
        p.setAlpha(int(max(0, min(a, 255))))
    if w:
        p.pressure = pressure
        p.dry = dry
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeJoin(sk.Paint.kRound_Join)
        p.setStrokeCap(sk.Paint.kRound_Cap)
    return p


def wash(a, b, *inks, positions=None):
    colors = [color(i[0], i[1]) if isinstance(i, tuple) else color(i) for i in inks]
    return sk.GradientShader.MakeLinear([a, b], colors, positions)


def sky(c, *inks, w=1280, h=540, positions=None):
    c.drawRect(sk.Rect.MakeWH(w, h), paint(wash((0, 0), (0, h), *inks, positions=positions)))


def glow(c, x, y, r, rgb, a=128):
    grad = sk.GradientShader.MakeRadial(
        (x, y), max(1.0, r),
        [color(rgb, a), color(rgb, a * 0.45), color(rgb, a * 0.12), color(rgb, 0)],
        [0.0, 0.38, 0.72, 1.0],
    )
    c.drawCircle(x, y, r, paint(grad))


def dot(c, x, y, rx, ry, rgb=INK, a=255, w=0, pressure=True, dry=False):
    c.drawOval(sk.Rect.MakeXYWH(x - rx, y - ry, rx * 2, ry * 2), paint(rgb, a, w, pressure, dry))


def box(c, x, y, w, h, rgb=INK, a=255):
    c.drawRect(sk.Rect.MakeXYWH(x, y, w, h), paint(rgb, a))


def line(c, x, y, u, v, w=1.0, rgb=INK, a=255, pressure=False, dry=False):
    c.drawLine(x, y, u, v, paint(rgb, a, w, pressure, dry))


@lru_cache(maxsize=1024)
def path(s: str) -> sk.Path:
    """Slash-separated commands: x y / line(2) | quad(4) | cubic(6)."""
    seg = [list(map(float, v.split())) for v in s.split("/")]
    p = sk.Path().moveTo(*seg[0])
    for part in seg[1:]:
        {2: p.lineTo, 4: p.quadTo, 6: p.cubicTo}[len(part)](*part)
    return p


def draw(c, s, rgb=INK, w=0, a=255, edge=INK, pressure=True, dry=False):
    p = path(s) if isinstance(s, str) else s
    if rgb is not None:
        c.drawPath(p, paint(rgb, a))
    if w:
        c.drawPath(p, paint(edge, a, w, pressure, dry))


def poly(c, points, rgb=INK, a=255, w=0, edge=INK, closed=True, pressure=False, dry=False):
    p = sk.Path().addPoly(points, closed)
    if rgb is not None:
        c.drawPath(p, paint(rgb, a))
    if w:
        c.drawPath(p, paint(edge, a, w, pressure, dry))


def ridge(c, y_base, amp, seed, rgb, a=255, x0=-40, x1=1320, steps=64,
          freq=0.006, haze_rgb=None, haze_h=140):
    """Layered Western Ghats / hill silhouette with optional soft valley wash."""
    rng = random.Random(seed)
    p1, p2, p3 = rng.uniform(0, 6.28), rng.uniform(0, 6.28), rng.uniform(0, 6.28)
    pts = [(x0, 580)]
    for i in range(steps + 1):
        x = x0 + (x1 - x0) * i / steps
        h = (
            sin(x * freq + p1) * 0.56
            + sin(x * freq * 2.13 + p2) * 0.28
            + cos(x * freq * 4.07 + p3) * 0.16
        ) * amp
        pts.append((x, y_base - h))
    pts.append((x1, 580))
    if haze_rgb is not None:
        grad = wash((0, y_base - amp), (0, y_base + haze_h), (rgb, a), (haze_rgb, a * 0.55))
        poly(c, pts, grad, a=255)
    else:
        poly(c, pts, rgb, a=a)
    return pts


def twig(c, points, width, rgb, seed, a=230, dry=7):
    """Tapered branch hull with flying-white broken bristle marks."""
    rng = random.Random(seed)
    total = max(1, len(points) - 1)
    for j, ((x, y), (u, v)) in enumerate(zip(points, points[1:])):
        dx, dy = u - x, v - y
        k = width / max(0.01, (dx * dx + dy * dy) ** 0.5)
        nx, ny = -dy * k, dx * k
        p, q = (total - j) / total, (total - j - 1) / total

        def pt(t, d):
            f = (p * (1 - t) + q * t) * d
            return x + t * dx + nx * f, y + t * dy + ny * f

        hull = [pt(0, -0.46), pt(0.36, -0.56), pt(1, -0.38), pt(1, 0.48), pt(0.62, 0.48), pt(0, 0.44)]
        c.drawPath(sk.Path().addPoly(hull, True), paint(rgb, a))
        for _ in range(dry):
            f = rng.uniform(-0.68, 0.68)
            line(
                c, *pt(rng.uniform(-0.04, 0.2), f), *pt(rng.uniform(0.54, 1.04), f + 0.04),
                max(0.35, width * p * rng.uniform(0.02, 0.09)),
                rgb if abs(f) > 0.34 else PAPER,
                a * rng.uniform(0.10, 0.42),
            )


def bloom(c, x, y, r, rgb, seed, a=68, rings=5):
    """Organic ink-wash bloom / mist cloud with stable seeded contour."""
    rng = random.Random(seed)
    for k in range(rings):
        cloud = []
        for j in range(28):
            angle = j * pi / 14
            reach = r * (1 - 0.13 * k) * rng.uniform(0.68, 1.28)
            cloud.append((x + cos(angle) * reach, y + sin(angle) * reach * 0.72))
        c.drawPath(sk.Path().addPoly(cloud, True), paint(rgb, a * 0.16))
    glow(c, x, y, r * 1.45, rgb, a * 0.55)


def mist_band(c, x, y, w, h, rgb, seed, a=52):
    """Soft horizontal ink mist ribbon drifting across hills or water."""
    rng = random.Random(seed)
    grad = wash((x, y - h), (x, y + h), (rgb, 0), (rgb, a), (rgb, a * 0.6), (rgb, 0))
    pts = []
    for i in range(25):
        u = i / 24
        px = x - w / 2 + u * w
        py = y - sin(u * pi) * h * rng.uniform(0.65, 1.25)
        pts.append((px, py))
    for i in range(24, -1, -1):
        u = i / 24
        px = x - w / 2 + u * w
        py = y + sin(u * pi) * h * rng.uniform(0.55, 1.15)
        pts.append((px, py))
    poly(c, pts, grad, a=255)


def dry_ribbon(c, points, width, rgb, seed, a=180, strands=6):
    """Multi-bristle dry brush sweep (ideal for Palai wind, cliffs, and clouds)."""
    rng = random.Random(seed)
    for s in range(strands):
        off = ((s / max(1, strands - 1)) - 0.5) * width
        p = sk.Path()
        started = False
        for i, (x, y) in enumerate(points):
            if rng.random() < 0.08 and i > 1 and i < len(points) - 2:
                started = False
                continue
            px, py = x + rng.uniform(-1.1, 1.1), y + off + rng.uniform(-0.8, 0.8)
            if not started:
                p.moveTo(px, py)
                started = True
            else:
                p.lineTo(px, py)
        w = max(0.6, width * rng.uniform(0.08, 0.24))
        c.drawPath(p, paint(rgb, a * rng.uniform(0.35, 0.88), w, pressure=False))


def vignette(c, rgb=0x160F0D, strength=95, w=1280, h=540):
    grad = sk.GradientShader.MakeRadial(
        (w * 0.5, h * 0.48), w * 0.68,
        [color(rgb, 0), color(rgb, strength * 0.35), color(rgb, strength)],
        [0.48, 0.80, 1.0],
    )
    c.drawRect(sk.Rect.MakeWH(w, h), paint(grad))


def fade_to_paper(c, amount: float, rgb: int = PAPER):
    if amount > 0.001:
        box(c, 0, 0, 1280, 540, rgb, min(255, amount * 255))
