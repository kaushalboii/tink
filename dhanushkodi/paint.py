"""Enhanced ink-wash drawing utilities built on xcm.engine.canvas."""
from contextlib import contextmanager
from functools import lru_cache
from math import cos, hypot, pi, sin
import os
import random

from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QColor, QFont, QFontDatabase, QFontMetricsF, QGuiApplication, QPainter

from xcm.engine import canvas as sk

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

INK = 0x151318
PAPER = 0xF5ECDC
FOAM = 0xF4F7FA
AMBER = 0xE6A146
LANTERN = 0xFFD27A
CRIMSON = 0xB83228
TURQ = 0x4E8E99
SLATE = 0x263245
STORM = 0x111722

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


def paint(rgb, a: float = 255, w: float = 0, pressure: bool = False):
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


def sky(c, *inks, positions=None, w=1280, h=540):
    c.drawRect(sk.Rect.MakeWH(w, h), paint(wash((0, 0), (0, h), *inks, positions=positions)))


def box(c, x, y, w, h, rgb=INK, a=255):
    c.drawRect(sk.Rect.MakeXYWH(x, y, w, h), paint(rgb, a))


def dot(c, x, y, rx, ry, rgb=INK, a=255, w=0):
    c.drawOval(sk.Rect.MakeXYWH(x - rx, y - ry, rx * 2, ry * 2), paint(rgb, a, w))


def line(c, x, y, u, v, w=1.0, rgb=INK, a=255, pressure=False):
    c.drawLine(x, y, u, v, paint(rgb, a, w, pressure=pressure))


def poly(c, pts, rgb=INK, a=255, w=0, edge=INK, closed=True):
    p = sk.Path().addPoly(pts, closed)
    if rgb is not None:
        c.drawPath(p, paint(rgb, a))
    if w:
        c.drawPath(p, paint(edge, a, w))


def glow(c, x, y, r, rgb, a=130):
    g = sk.GradientShader.MakeRadial(
        (x, y), max(1.0, r),
        [argb(rgb, a), argb(rgb, a * 0.45), argb(rgb, a * 0.12), argb(rgb, 0)],
        [0.0, 0.36, 0.72, 1.0],
    )
    c.drawCircle(x, y, r, paint(g))


def bloom(c, x, y, r, rgb, seed, a=70, rings=5, squash=0.68):
    rng = random.Random(seed)
    for k in range(rings):
        pts = []
        for j in range(28):
            ang = j * pi / 14
            reach = r * (1.0 - 0.13 * k) * rng.uniform(0.68, 1.28)
            pts.append((x + cos(ang) * reach, y + sin(ang) * reach * squash))
        poly(c, pts, rgb, a=a * 0.16)
    glow(c, x, y, r * 1.45, rgb, a * 0.48)


def mist_band(c, x, y, w, h, rgb, seed, a=52):
    rng = random.Random(seed)
    grad = wash((x, y - h), (x, y + h), (rgb, 0), (rgb, a), (rgb, a * 0.6), (rgb, 0))
    pts = []
    for i in range(25):
        u = i / 24
        pts.append((x - w / 2 + u * w, y - sin(u * pi) * h * rng.uniform(0.65, 1.25)))
    for i in range(24, -1, -1):
        u = i / 24
        pts.append((x - w / 2 + u * w, y + sin(u * pi) * h * rng.uniform(0.55, 1.15)))
    poly(c, pts, grad, a=255)


def dry_sweep(c, pts, width, rgb, seed, a=170, strands=6):
    rng = random.Random(seed)
    for s in range(strands):
        off = ((s / max(1, strands - 1)) - 0.5) * width
        p = sk.Path()
        started = False
        for i, (x, y) in enumerate(pts):
            if rng.random() < 0.08 and 0 < i < len(pts) - 1:
                started = False
                continue
            px, py = x + rng.uniform(-1.0, 1.0), y + off + rng.uniform(-0.8, 0.8)
            if not started:
                p.moveTo(px, py)
                started = True
            else:
                p.lineTo(px, py)
        c.drawPath(p, paint(rgb, a * rng.uniform(0.32, 0.9), max(0.6, width * rng.uniform(0.08, 0.24))))


def text_center(c, text, x, y, family, size, rgb=0xFFF8EC, a=1.0,
                bold=False, tracking=0.0, shadow=0xC00E0C12, shadow_y=1.8):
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
        p.setOpacity(max(0.0, min(1.0, a * 0.72)))
        p.setPen(QColor.fromRgba(shadow))
        p.drawText(QPointF(dx, dy + shadow_y), text)
    p.setOpacity(max(0.0, min(1.0, a)))
    p.setPen(QColor.fromRgba(argb(rgb, 255)))
    p.drawText(QPointF(dx, dy), text)
    p.restore()


def vignette(c, rgb=0x0B0E14, strength=92):
    g = sk.GradientShader.MakeRadial(
        (640, 260), 860,
        [argb(rgb, 0), argb(rgb, strength * 0.38), argb(rgb, strength)],
        [0.45, 0.78, 1.0],
    )
    c.drawRect(sk.Rect.MakeWH(1280, 540), paint(g))


def fade(c, amount: float, rgb: int = PAPER):
    if amount > 0.002:
        box(c, 0, 0, 1280, 540, rgb, min(255, amount * 255))


def palmyra_palm(c, x, y, h, bend, wind, seed=1, rgb=0x16171F, a=235):
    """Curved wind-whipped coastal palmyra palm silhouette."""
    rng = random.Random(seed)
    tx = x + bend * h * 0.25 + wind * h * 0.14
    ty = y - h
    cx = x + (tx - x) * 0.36
    cy = y - h * 0.56
    p = sk.Path().moveTo(x - 3.6, y).quadTo(cx - 2.0, cy, tx - 1.4, ty).lineTo(tx + 1.4, ty).quadTo(cx + 2.6, cy, x + 4.2, y).close()
    c.drawPath(p, paint(rgb, a))
    # Layered arching fronds swept strongly by wind direction
    for ang_deg in (-168, -142, -112, -78, -42, -8, 22):
        ang = (ang_deg + wind * 28) * pi / 180
        fl = h * rng.uniform(0.24, 0.33)
        mx = tx + cos(ang) * fl * 0.58 + wind * fl * 0.28
        my = ty + sin(ang) * fl * 0.52 - 5
        fx = tx + cos(ang) * fl + wind * fl * 0.58
        fy = ty + sin(ang) * fl * 0.65 + 10
        fp = sk.Path().moveTo(tx, ty).quadTo(mx, my, fx, fy)
        c.drawPath(fp, paint(rgb, a * 0.94, 2.3))
        for off in (-0.18, 0.0, 0.18):
            wx = mx + cos(ang + off) * fl * 0.58 + wind * 9
            wy = my + sin(ang + off) * fl * 0.48 + 12
            line(c, mx, my, wx, wy, 1.0, rgb, a * 0.78)


def rain_sheet(c, n, count, angle_dx, speed_min, speed_max, rgb=0xDCE8F4, a_max=105, seed=901):
    rng = random.Random(seed)
    for _ in range(count):
        bx = rng.uniform(-160, 1480)
        by = rng.uniform(-120, 560)
        spd = rng.uniform(speed_min, speed_max)
        rlen = rng.uniform(22, 48)
        rx = (bx + n * spd * angle_dx) % 1560 - 140
        ry = (by + n * spd) % 680 - 70
        line(c, rx, ry, rx + rlen * angle_dx, ry + rlen, rng.uniform(0.65, 1.35), rgb, rng.uniform(a_max * 0.35, a_max))


def lightning_bolt(c, x, y, seed, intensity):
    if intensity <= 0.03:
        return
    rng = random.Random(seed)
    p = sk.Path().moveTo(x, y)
    cx, cy = x, y
    branches = []
    for i in range(10):
        cx += rng.uniform(-34, 34)
        cy += rng.uniform(26, 40)
        p.lineTo(cx, cy)
        if i in (2, 4, 6):
            branches.append((cx, cy, rng.choice((-1, 1))))
    c.drawPath(p, paint(0xB8D8FF, 120 * intensity, 11.0))
    c.drawPath(p, paint(0xFFFFFF, 250 * intensity, 2.8))
    for bx, by, side in branches:
        bp = sk.Path().moveTo(bx, by)
        ux, uy = bx, by
        for _ in range(4):
            ux += side * rng.uniform(14, 34)
            uy += rng.uniform(16, 30)
            bp.lineTo(ux, uy)
        c.drawPath(bp, paint(0xE8F2FF, 185 * intensity, 1.5))


def draw_steam_train(c, x, y, scale, n, headlight=0.0, wind=0.25, steam_heavy=1.0):
    """Iconic 1964 steam locomotive (#653), tender & 3 illuminated passenger carriages."""
    with place(c, x, y, scale):
        # Volumetric golden headlight cone slicing into dusk/storm mist
        if headlight > 0.01:
            cone = wash((102, -31), (470, -31), (0xFFF2C2, 165 * headlight), (0xFFD87A, 78 * headlight), (0xFFD87A, 0))
            poly(c, [(102, -38), (470, -108), (470, 32), (102, -23)], cone, a=255)
            glow(c, 102, -30, 38, 0xFFF3C6, 195 * headlight)

        # Billowing layered ink-wash steam plumes trailing backward in the gale
        for i in range(11):
            u = i / 10
            sx = 78 - u * (240 + wind * 220) + sin(n * 0.1 + i * 0.8) * 9
            sy = -58 - u * (38 - wind * 18) - ((n * 1.1 + i * 17) % 18) * 0.4
            sr = (12 + u * 36) * steam_heavy
            col = 0xD8DCE4 if i < 4 else 0x8F98A8
            bloom(c, sx, sy, sr, col, 700 + i, a=(115 - u * 78) * steam_heavy, rings=3, squash=0.65)

        # Passenger carriages (3 cars linked behind tender)
        for idx, cx in enumerate((-374, -242, -110)):
            # Coupling
            line(c, cx + 116, -12, cx + 132, -12, 3.0, INK, 245)
            # Coach body & curved roof
            box(c, cx, -42, 118, 32, 0x16141A, 250)
            poly(c, [(cx - 3, -42), (cx + 121, -42), (cx + 114, -50), (cx + 4, -50)], 0x0F0E13, 252)
            # Subtle brass coach stripe
            line(c, cx + 4, -18, cx + 114, -18, 1.4, 0xB88746, 125)
            # Warm glowing passenger windows (flicker softly in storm)
            for wi in range(5):
                wx = cx + 11 + wi * 20
                fl = 0.88 + 0.12 * sin(n * 0.17 + idx * 2 + wi)
                glow(c, wx + 6, -29, 14, AMBER, 58 * fl)
                box(c, wx, -35, 13, 12, blend(0xD98A36, 0xFFE8A3, 0.72 * fl), 238)
                # Subtle silhouette of a seated passenger
                if (idx + wi) % 2 == 0:
                    dot(c, wx + 6.5, -26.5, 2.7, 3.0, 0x3D2618, 170)
            # Bogie wheels
            for wx in (cx + 18, cx + 32, cx + 86, cx + 100):
                dot(c, wx, -6, 6.2, 6.2, 0x0B0A0E, 255)
                dot(c, wx, -6, 2.4, 2.4, 0x555864, 180)

        # Coal tender + locomotive cab & cylindrical boiler
        box(c, -2, -40, 42, 28, 0x131117, 252)
        box(c, 42, -52, 24, 42, 0x110F14, 252)
        box(c, 47, -46, 13, 11, 0xFFCE70, 225)  # cab firebox glow window
        box(c, 64, -40, 38, 28, 0x131117, 252)
        # Smokebox dome, tall funnel & cowcatcher
        box(c, 74, -56, 11, 18, 0x100F14, 252)
        poly(c, [(71, -57), (88, -57), (85, -52), (74, -52)], 0x100F14, 252)
        dot(c, 68, -41, 6.5, 5.5, 0x131117, 252)
        poly(c, [(102, -12), (118, -3), (102, -3)], 0x100F14, 252)
        # Brass boiler bands
        for bx in (70, 84, 96):
            line(c, bx, -40, bx, -12, 1.1, 0xC6954C, 120)
        # Spinning spoked drive wheels + connecting rod animation
        ang = n * 0.24
        rod_x = cos(ang) * 4.5
        rod_y = sin(ang) * 4.5
        for wx in (54, 72, 90):
            dot(c, wx, -8, 8.2, 8.2, 0x09080C, 255)
            dot(c, wx, -8, 5.2, 5.2, 0x2F313B, 220, w=1.0)
            line(c, wx, -8, wx + cos(ang) * 6, -8 + sin(ang) * 6, 1.1, 0x8A8E9A, 165)
        line(c, 54 + rod_x, -8 + rod_y, 90 + rod_x, -8 + rod_y, 1.9, 0xA2A6B0, 225)
        # Headlight glass rim
        dot(c, 102, -30, 3.6, 3.6, 0xFFF7D4, 255)


def draw_church_ruin(c, x, y, scale, rgb=0x2B2F34, rim=0xF6EAD4, a=245):
    """Iconic roofless coral-stone arched church ruin of Dhanushkodi."""
    with place(c, x, y, scale):
        # Weathered stepped coral-stone nave facade
        wall = (
            sk.Path()
            .moveTo(-78, 0).lineTo(-78, -88).lineTo(-68, -96).lineTo(-42, -98)
            .lineTo(-34, -126).lineTo(-22, -138).lineTo(0, -158)
            .lineTo(18, -142).lineTo(28, -124).lineTo(36, -98)
            .lineTo(66, -94).lineTo(78, -78).lineTo(78, 0).close()
        )
        c.drawPath(wall, paint(rgb, a))
        # Tall open gothic-coastal arched doorway showing dawn sky straight through!
        door = sk.Path().moveTo(-18, 0).lineTo(-18, -56).cubicTo(-18, -78, 18, -78, 18, -56).lineTo(18, 0).close()
        c.drawPath(door, paint(0xDCEAF0, a * 0.92))
        # Two flanking lancet arch windows open to the bright sky
        for wx in (-49, 49):
            win = sk.Path().moveTo(wx - 9, -26).lineTo(wx - 9, -58).cubicTo(wx - 9, -71, wx + 9, -71, wx + 9, -58).lineTo(wx + 9, -26).close()
            c.drawPath(win, paint(0xDCEAF0, a * 0.88))
        # Rose window hole high under the broken gable
        dot(c, 0, -110, 11, 11, 0xE6F1F5, a * 0.9)
        # Broken stone cross silhouette leaning slightly against time
        line(c, 0, -156, 2, -182, 3.2, rgb, a)
        line(c, -8, -172, 11, -171, 2.8, rgb, a)
        # Subtle crumbling stone sunlit edge rim
        line(c, -78, -88, -34, -126, 1.5, rim, 120)
        line(c, 0, -158, 78, -78, 1.5, rim, 155)
        # Broken side aisle wall receding left
        poly(c, [(-128, 0), (-128, -54), (-112, -62), (-78, -52), (-78, 0)], blend(rgb, 0x4E5C63, 0.3), a * 0.85)
