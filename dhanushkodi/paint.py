"""Authentic sumi-e ink-wash vocabulary built directly on xcm.engine & reed.py."""
from contextlib import contextmanager
from functools import lru_cache
from math import cos, pi, sin
import os
import random

from PySide6.QtCore import QPointF
from PySide6.QtGui import QColor, QFont, QFontDatabase, QFontMetricsF, QGuiApplication

from xcm.engine import canvas as sk
from xcm.v2.shots.reed import (K as SUMI, W as RICE, blade, drag, loaded,
                               mist as ink_mist, spray, sweep,
                               wash as ink_cloud)

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

INK = 0x100D12
CHARCOAL = 0x2B272E
GREY = 0x6F6B72
PAPER = 0xF7F3EC
FOAM = 0xFCFBF8
AMBER = 0xD88732
LANTERN = 0xF5BE58
CRIMSON = 0xB82D26
VERMILION = 0xC9382B
INDIGO = 0x27354A
TURQ = 0x3F7F8A
SLATE = 0x222C3B
STORM = 0x0E1218

_APP = None


def ensure_app():
    global _APP
    if _APP is None and QGuiApplication.instance() is None:
        _APP = QGuiApplication(["dhanushkodi"])


@lru_cache(maxsize=4)
def tamil_font() -> str:
    ensure_app()
    fams = set(QFontDatabase.families())
    for name in ("Tamil Sangam MN", "Tamil MN", "Noto Serif Tamil", "Noto Sans Tamil", "Serif"):
        if name in fams or name == "Serif":
            return name
    return "Serif"


@lru_cache(maxsize=4)
def serif_font() -> str:
    ensure_app()
    fams = set(QFontDatabase.families())
    for name in ("Georgia", "Palatino", "Baskerville", "Times New Roman", "Serif"):
        if name in fams or name == "Serif":
            return name
    return "Serif"


def ease(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def phase(n: float, a: float, b: float) -> float:
    if b <= a:
        return 1.0 if n >= b else 0.0
    return ease((n - a) / (b - a))


def key(n: float, *keys):
    if n <= keys[0][0]:
        return keys[0][1]
    for (a, l), (b, r) in zip(keys, keys[1:]):
        if n < b:
            return l + (r - l) * ease((n - a) / (b - a))
    return keys[-1][1]


def argb(rgb: int, a: float = 255) -> int:
    return (max(0, min(255, int(round(a)))) << 24) | (rgb & 0xFFFFFF)


def blend(c1: int, c2: int, t: float) -> int:
    t = max(0.0, min(1.0, t))
    r = round(((c1 >> 16) & 255) * (1 - t) + ((c2 >> 16) & 255) * t)
    g = round(((c1 >> 8) & 255) * (1 - t) + ((c2 >> 8) & 255) * t)
    b = round((c1 & 255) * (1 - t) + (c2 & 255) * t)
    return (r << 16) | (g << 8) | b


def paint(rgb, a: float = 255, w: float = 0, pressure: bool = True):
    """Default pressure=True routes dark strokes through xcm.engine.contour's 3-layer nib."""
    p = sk.Paint(AntiAlias=True)
    if isinstance(rgb, int):
        p.setColor(argb(rgb, a))
    else:
        p.setShader(rgb)
        p.setAlpha(int(max(0, min(255, a))))
    if w:
        p.pressure = pressure
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeCap(sk.Paint.kRound_Cap)
        p.setStrokeJoin(sk.Paint.kRound_Join)
    return p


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


def wash(a, b, *inks, positions=None):
    cols = [argb(i[0], i[1]) if isinstance(i, tuple) else argb(i) for i in inks]
    return sk.GradientShader.MakeLinear([a, b], cols, positions)


def rice_paper(c, tint: int = PAPER, wash_col: int = 0xC8C2BA, wash_a: int = 58, seed: int = 11):
    """Bright breathable sumi-e rice paper base with soft granulated pigment wash."""
    box(c, 0, 0, 1280, 540, tint, 255)
    ink_cloud(c, seed, wash_col, wash_a)


def sky(c, *inks, positions=None, w=1280, h=540):
    c.drawRect(sk.Rect.MakeWH(w, h), paint(wash((0, 0), (0, h), *inks, positions=positions)))


def box(c, x, y, w, h, rgb=INK, a=255):
    c.drawRect(sk.Rect.MakeXYWH(x, y, w, h), paint(rgb, a))


def dot(c, x, y, rx, ry, rgb=INK, a=255, w=0, pressure=True):
    c.drawOval(sk.Rect.MakeXYWH(x - rx, y - ry, rx * 2, ry * 2), paint(rgb, a, w, pressure=pressure))


def line(c, x, y, u, v, w=1.4, rgb=INK, a=255, pressure=True):
    c.drawLine(x, y, u, v, paint(rgb, a, w, pressure=pressure))


def poly(c, pts, rgb=INK, a=255, w=0, edge=INK, closed=True, pressure=True):
    p = sk.Path().addPoly(pts, closed)
    if rgb is not None:
        c.drawPath(p, paint(rgb, a))
    if w:
        c.drawPath(p, paint(edge, a, w, pressure=pressure))


def glow(c, x, y, r, rgb, a=130):
    g = sk.GradientShader.MakeRadial(
        (x, y), max(1.0, r),
        [argb(rgb, a), argb(rgb, a * 0.42), argb(rgb, a * 0.1), argb(rgb, 0)],
        [0.0, 0.36, 0.74, 1.0],
    )
    c.drawCircle(x, y, r, paint(g))


def ink_bank(c, x, y, w, h, rgb, seed, a=120):
    """Organic feathered sumi-e cloud wash (no rectangular texture edges)."""
    rng = random.Random(seed * 97 + 13)
    for k in range(3):
        cx = x + rng.uniform(-w * 0.22, w * 0.22)
        cy = y + rng.uniform(-h * 0.14, h * 0.14)
        rx = w * rng.uniform(0.32, 0.48)
        ry = h * rng.uniform(0.36, 0.56)
        ink_mist(c, cx, cy, rx, ry, rgb, int(a * rng.uniform(0.45, 0.72)))


def bloom(c, x, y, r, rgb, seed, a=70, rings=5, squash=0.65):
    rng = random.Random(seed)
    for k in range(rings):
        pts = []
        for j in range(28):
            ang = j * pi / 14
            reach = r * (1.0 - 0.13 * k) * rng.uniform(0.68, 1.28)
            pts.append((x + cos(ang) * reach, y + sin(ang) * reach * squash))
        poly(c, pts, rgb, a=a * 0.15)
    glow(c, x, y, r * 1.35, rgb, a * 0.35)


def mist_band(c, x, y, w, h, rgb, seed, a=52):
    ink_mist(c, x, y, w * 0.56, h * 1.35, rgb, int(a))


def dry_sweep(c, pts, width, rgb, seed, a=185, strands=8):
    """True flying-white ribbon routed through reed.py's drag() engine."""
    if len(pts) < 3:
        return
    knots = [(x, y, width * (0.45 + 0.55 * sin(pi * i / (len(pts) - 1)))) for i, (x, y) in enumerate(pts)]
    drag(c, knots, rgb, int(a), seed)


def text_center(c, text, x, y, family, size, rgb=0x161216, a=1.0,
                bold=False, tracking=0.0, shadow=0, shadow_y=1.6):
    ensure_app()
    font = QFont(family)
    font.setPointSizeF(size)
    if bold:
        font.setBold(True)
    if tracking:
        font.setLetterSpacing(QFont.AbsoluteSpacing, tracking)
    metrics = QFontMetricsF(font)
    w = metrics.horizontalAdvance(text)
    asc = metrics.ascent()
    p = c.p
    p.save()
    p.setFont(font)
    dx, dy = x - w * 0.5, y + asc * 0.34
    if shadow:
        p.setOpacity(max(0.0, min(1.0, a * 0.7)))
        p.setPen(QColor.fromRgba(shadow))
        p.drawText(QPointF(dx, dy + shadow_y), text)
    p.setOpacity(max(0.0, min(1.0, a)))
    p.setPen(QColor.fromRgba(argb(rgb, 255)))
    p.drawText(QPointF(dx, dy), text)
    p.restore()


def vignette(c, rgb=0x26201D, strength=56):
    g = sk.GradientShader.MakeRadial(
        (640, 265), 860,
        [argb(rgb, 0), argb(rgb, strength * 0.32), argb(rgb, strength)],
        [0.52, 0.82, 1.0],
    )
    c.drawRect(sk.Rect.MakeWH(1280, 540), paint(g))


def fade(c, amount: float, rgb: int = PAPER):
    if amount > 0.002:
        box(c, 0, 0, 1280, 540, rgb, min(255, amount * 255))


def palmyra_palm(c, x, y, h, bend, wind, seed=1, rgb=INK, a=240):
    """Calligraphic sumi-e coastal palmyra with tapered blade fronds & split bristles."""
    rng = random.Random(seed)
    tx = x + bend * h * 0.25 + wind * h * 0.16
    ty = y - h
    knots = []
    for i in range(13):
        u = i / 12
        q = 1 - u
        cx = x + (tx - x) * 0.34
        cy = y - h * 0.58
        px = q * q * x + 2 * q * u * cx + u * u * tx
        py = q * q * y + 2 * q * u * cy + u * u * ty
        r = (5.6 * (1 - u * 0.58)) * (0.9 + 0.15 * sin(u * 18))
        knots.append((px, py, r))
    loaded(c, knots, rgb, int(a), seed, dry=5)
    # Tapered ink blades sweeping gracefully in the wind
    for ang_deg in (-168, -142, -112, -78, -42, -8, 22):
        ang = (ang_deg + wind * 32) * pi / 180
        fl = h * rng.uniform(0.26, 0.36)
        mx = tx + cos(ang) * fl * 0.56 + wind * fl * 0.3
        my = ty + sin(ang) * fl * 0.52 - 6
        fx = tx + cos(ang) * fl + wind * fl * 0.68
        fy = ty + sin(ang) * fl * 0.65 + 12
        blade(c, tx, ty, mx, my, fx, fy, 4.6, rgb, int(a * 0.92))
        for off in (-0.2, 0.0, 0.2):
            wx = mx + cos(ang + off) * fl * 0.62 + wind * 12
            wy = my + sin(ang + off) * fl * 0.5 + 14
            blade(c, mx, my, (mx + wx) * 0.5, (my + wy) * 0.5 - 3, wx, wy, 2.1, rgb, int(a * 0.72))


def rain_sheet(c, n, count, angle_dx, speed_min, speed_max, rgb=0x2B303A, a_max=96, seed=901):
    """Crisp ink-brush rain streaks (dark on bright rice paper, pale on storm)."""
    rng = random.Random(seed)
    for _ in range(count):
        bx = rng.uniform(-160, 1480)
        by = rng.uniform(-120, 560)
        spd = rng.uniform(speed_min, speed_max)
        rlen = rng.uniform(24, 52)
        rx = (bx + n * spd * angle_dx) % 1560 - 140
        ry = (by + n * spd) % 680 - 70
        line(c, rx, ry, rx + rlen * angle_dx, ry + rlen, rng.uniform(0.6, 1.4),
             rgb, rng.uniform(a_max * 0.35, a_max), pressure=False)


def lightning_bolt(c, x, y, seed, intensity):
    if intensity <= 0.03:
        return
    rng = random.Random(seed)
    pts = [(x, y)]
    cx, cy = x, y
    branches = []
    for i in range(10):
        cx += rng.uniform(-34, 34)
        cy += rng.uniform(26, 40)
        pts.append((cx, cy))
        if i in (2, 4, 6):
            branches.append((cx, cy, rng.choice((-1, 1))))
    p = sk.Path().addPoly(pts, False)
    c.drawPath(p, paint(0xFFFFFF, 165 * intensity, 12.0, pressure=False))
    c.drawPath(p, paint(0xFFFFFF, 250 * intensity, 3.0, pressure=False))
    for bx, by, side in branches:
        bpts = [(bx, by)]
        ux, uy = bx, by
        for _ in range(4):
            ux += side * rng.uniform(14, 34)
            uy += rng.uniform(16, 30)
            bpts.append((ux, uy))
        c.drawPath(sk.Path().addPoly(bpts, False), paint(0xFFFFFF, 195 * intensity, 1.6, pressure=False))


def draw_steam_train(c, x, y, scale, n, headlight=0.0, wind=0.25, steam_heavy=1.0, ink_col=INK):
    """Hand-brushed sumi-e Train #653 with sweeping dry-brush smoke ribbons & spatters."""
    with place(c, x, y, scale):
        # Sweeping calligraphic ink-wash smoke ribbon tearing backward in the wind!
        smoke_curve = (
            78, -56,
            18 - wind * 40, -110 + wind * 20,
            -120 - wind * 140, -96 + wind * 32,
            -290 - wind * 220, -124 + wind * 48 + sin(n * 0.08) * 14,
        )
        sweep(c, smoke_curve, 36 * steam_heavy, 0x3D3A42, int(155 * min(1.2, steam_heavy)), 701)
        sweep(c, (
            76, -54,
            -10 - wind * 60, -82,
            -155 - wind * 120, -78 + sin(n * 0.06) * 10,
            -265 - wind * 190, -72,
        ), 19 * steam_heavy, 0x1E1C22, int(165 * min(1.2, steam_heavy)), 702)
        spray(c, 703, -60 - wind * 80, -96, 130, 32, 32, 4.2, 0x2B2830, 95)

        # Warm glowing headlight beam (subtle luminous amber cone)
        if headlight > 0.01:
            cone = wash((102, -31), (450, -31),
                        (0xF6C666, 150 * headlight), (0xE6A146, 52 * headlight), (0xE6A146, 0))
            poly(c, [(102, -39), (450, -104), (450, 30), (102, -23)], cone, a=255)
            glow(c, 102, -30, 42, 0xF5BE58, 165 * headlight)

        # Passenger carriages framed with raw oblique-nib ink lines
        for idx, cx in enumerate((-374, -242, -110)):
            line(c, cx + 116, -12, cx + 132, -12, 3.0, ink_col, 240, pressure=False)
            box(c, cx, -42, 118, 32, ink_col, 238)
            c.drawRect(sk.Rect.MakeXYWH(cx, -42, 118, 32), paint(ink_col, 250, 2.8, pressure=True))
            poly(c, [(cx - 4, -42), (cx + 122, -42), (cx + 114, -50), (cx + 4, -50)], ink_col, 248)
            # Warm vermilion-amber lit passenger windows
            for wi in range(5):
                wx = cx + 11 + wi * 20
                fl = 0.88 + 0.12 * sin(n * 0.17 + idx * 2 + wi)
                glow(c, wx + 6, -29, 15, AMBER, 52 * fl)
                box(c, wx, -35, 13, 12, blend(0xC95A2E, 0xFFE39E, 0.7 * fl), 240)
            for wx in (cx + 18, cx + 32, cx + 86, cx + 100):
                dot(c, wx, -6, 6.2, 6.2, ink_col, 255)

        # Tender + locomotive cab + boiler with nib contour & spatters
        box(c, -2, -40, 42, 28, ink_col, 248)
        box(c, 42, -52, 24, 42, ink_col, 250)
        box(c, 47, -46, 13, 11, 0xF5BE58, 235)
        box(c, 64, -40, 38, 28, ink_col, 248)
        box(c, 74, -56, 11, 18, ink_col, 252)
        poly(c, [(71, -57), (88, -57), (85, -52), (74, -52)], ink_col, 252)
        poly(c, [(102, -12), (118, -3), (102, -3)], ink_col, 252)
        ang = n * 0.24
        for wx in (54, 72, 90):
            dot(c, wx, -8, 8.2, 8.2, ink_col, 255)
            line(c, wx, -8, wx + cos(ang) * 6, -8 + sin(ang) * 6, 1.1, PAPER, 145, pressure=False)
        line(c, 54 + cos(ang) * 4.5, -8 + sin(ang) * 4.5,
             90 + cos(ang) * 4.5, -8 + sin(ang) * 4.5, 2.0, 0xD2CCC2, 195, pressure=False)
        dot(c, 102, -30, 3.6, 3.6, 0xFFF5CC, 255)


def draw_church_ruin(c, x, y, scale, rgb=INK, sky_col=PAPER, a=240):
    """Expressive hand-brushed roofless coral-stone church ruin with oblique-nib outlines."""
    with place(c, x, y, scale):
        # Weathered soft grey side wall wash
        poly(c, [(-132, 0), (-128, -56), (-110, -64), (-78, -52), (-78, 0)], 0x62686E, 145)
        wall = (
            sk.Path()
            .moveTo(-78, 0).lineTo(-78, -88).lineTo(-66, -98).lineTo(-42, -98)
            .lineTo(-34, -126).lineTo(-22, -138).lineTo(0, -160)
            .lineTo(18, -142).lineTo(28, -124).lineTo(36, -98)
            .lineTo(66, -94).lineTo(78, -78).lineTo(78, 0).close()
        )
        c.drawPath(wall, paint(0x1E2126, a))
        # Real oblique-nib brush edge wrapping the stone facade!
        c.drawPath(wall, paint(rgb, 255, 5.2, pressure=True))
        # Open sky showing right through archway, lancets & rose hole
        door = sk.Path().moveTo(-18, 0).lineTo(-18, -56).cubicTo(-18, -78, 18, -78, 18, -56).lineTo(18, 0).close()
        c.drawPath(door, paint(sky_col, 255))
        c.drawPath(door, paint(rgb, 215, 2.2, pressure=True))
        for wx in (-49, 49):
            win = sk.Path().moveTo(wx - 9, -26).lineTo(wx - 9, -58).cubicTo(wx - 9, -71, wx + 9, -71, wx + 9, -58).lineTo(wx + 9, -26).close()
            c.drawPath(win, paint(sky_col, 255))
            c.drawPath(win, paint(rgb, 195, 1.8, pressure=True))
        dot(c, 0, -110, 11, 11, sky_col, 255)
        dot(c, 0, -110, 11, 11, rgb, 210, w=1.9, pressure=True)
        # Dry-brush weathering spatters along the crumbling cornice
        spray(c, 922, 0, -118, 56, 34, 28, 3.8, 0x2B2A2E, 125)
        # Leaning stone cross drawn with tapered calligraphic strokes
        blade(c, 0, -156, 0, -172, 2, -186, 3.0, rgb, 250)
        blade(c, -10, -172, 1, -173, 12, -171, 2.4, rgb, 245)
