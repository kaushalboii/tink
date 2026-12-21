"""Sumi-e & molten zari ink-wash primitives for Kanchipuram — One Gold Thread."""
from contextlib import contextmanager
from functools import lru_cache
from math import cos, pi, sin
import os
import random

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QFontDatabase, QFontMetricsF, QGuiApplication

from xcm.engine import canvas as sk
from xcm.v2.shots.reed import (blade, drag, loaded, mist as ink_mist, spray,
                               sweep, wash as ink_cloud)

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

# Authentic Kanchipuram sumi-e palette: wide rice paper + charcoal ink + ONE molten zari gold accent
PAPER = 0xF8F3EA
PAPER_WARM = 0xF2EADC
PAPER_COOL = 0xF0ECE4
INK = 0x110E11
CHARCOAL = 0x262226
SLATE_INK = 0x4E4A4E
ASH = 0x8E8986
ZARI_DARK = 0x8C5E14
ZARI = 0xC89228
ZARI_MID = 0xE5B64E
ZARI_GLINT = 0xFAE29A
SEAL_RED = 0xAD2E24

_APP = None


def ensure_app():
    global _APP
    if _APP is None and QGuiApplication.instance() is None:
        _APP = QGuiApplication(["kanchipuram"])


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


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def argb(rgb: int, a: float = 255) -> int:
    return (max(0, min(255, int(round(a)))) << 24) | (rgb & 0xFFFFFF)


def blend(c1: int, c2: int, t: float) -> int:
    t = max(0.0, min(1.0, t))
    r = round(((c1 >> 16) & 255) * (1 - t) + ((c2 >> 16) & 255) * t)
    g = round(((c1 >> 8) & 255) * (1 - t) + ((c2 >> 8) & 255) * t)
    b = round((c1 & 255) * (1 - t) + (c2 & 255) * t)
    return (r << 16) | (g << 8) | b


def paint(rgb, a: float = 255, w: float = 0, pressure: bool = True):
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


def rice_paper(c, tint: int = PAPER, wash_col: int = 0xCFC6B8, wash_a: int = 48, seed: int = 17):
    """Expansive warm rice paper base with delicate full-bleed pigment granulation."""
    box(c, 0, 0, 1280, 540, tint, 255)
    ink_cloud(c, seed, wash_col, wash_a)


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


def glow(c, x, y, r, rgb, a=110):
    g = sk.GradientShader.MakeRadial(
        (x, y), max(1.0, r),
        [argb(rgb, a), argb(rgb, a * 0.42), argb(rgb, a * 0.08), argb(rgb, 0)],
        [0.0, 0.34, 0.72, 1.0],
    )
    c.drawCircle(x, y, r, paint(g))


def ink_bank(c, x, y, w, h, rgb, seed, a=75):
    """Feathered radial ink mist bank with zero rectangular edges."""
    rng = random.Random(seed * 131 + 7)
    for _ in range(3):
        cx = x + rng.uniform(-w * 0.24, w * 0.24)
        cy = y + rng.uniform(-h * 0.16, h * 0.16)
        rx = w * rng.uniform(0.32, 0.50)
        ry = h * rng.uniform(0.36, 0.56)
        ink_mist(c, cx, cy, rx, ry, rgb, int(a * rng.uniform(0.42, 0.74)))


def paper_margins(c, margin_x=34, margin_y=20, ink_a=40, gold_a=120):
    """Subtle museum handscroll hairline framing that lets the rice paper breathe."""
    line(c, margin_x, margin_y, 1280 - margin_x, margin_y, 0.9, INK, ink_a, pressure=False)
    line(c, margin_x, 540 - margin_y, 1280 - margin_x, 540 - margin_y, 0.9, INK, ink_a, pressure=False)
    # Delicate corner zari ticks
    L = 18
    for sx, dx in ((margin_x, L), (1280 - margin_x, -L)):
        for sy, dy in ((margin_y, L), (540 - margin_y, -L)):
            line(c, sx, sy, sx + dx, sy, 1.4, ZARI, gold_a, pressure=False)
            line(c, sx, sy, sx, sy + dy, 1.4, ZARI, gold_a, pressure=False)


def zari_thread(c, pts, w=2.2, a=240, glint=0.6):
    """Luminous molten gold silk filament: dark bronze core + bright zari glint."""
    if len(pts) < 2:
        return
    p = sk.Path().addPoly(pts, False)
    c.drawPath(p, paint(ZARI_MID, a * 0.22, w * 3.6, pressure=False))
    c.drawPath(p, paint(ZARI_DARK, a * 0.78, w * 1.45, pressure=False))
    c.drawPath(p, paint(ZARI_MID, a, w * 0.95, pressure=False))
    if glint > 0.05:
        c.drawPath(p, paint(ZARI_GLINT, a * glint, max(0.6, w * 0.42), pressure=False))


def zari_ribbon(c, knots, seed=1, a=235, glint=True):
    """Broad brushed molten zari gold calligraphy ribbon built with reed.loaded()."""
    if len(knots) < 3:
        return
    loaded(c, knots, ZARI_DARK, int(a * 0.78), seed, dry=5)
    inner = [(x, y, max(0.8, r * 0.68)) for x, y, r in knots]
    loaded(c, inner, ZARI_MID, int(a * 0.94), seed + 17, dry=3)
    if glint:
        pts = [(x, y - r * 0.14) for x, y, r in knots]
        c.drawPath(sk.Path().addPoly(pts, False), paint(ZARI_GLINT, a * 0.72, 1.5, pressure=False))


def ink_hatch_rect(c, x, y, w, h, step=8, angle_deg=0, col=INK, a=95, lw=1.0, seed=1):
    """Rhythmic hand-inked weaving crosshatch inside a rectangular silk band."""
    rng = random.Random(seed)
    if angle_deg == 0:
        yy = y + step * 0.5
        while yy < y + h:
            jx = rng.uniform(-1.5, 1.5)
            line(c, x + jx, yy, x + w + rng.uniform(-1.5, 1.5), yy + rng.uniform(-0.8, 0.8),
                 lw * rng.uniform(0.75, 1.2), col, a * rng.uniform(0.68, 1.05), pressure=False)
            yy += step
    else:
        xx = x + step * 0.5
        while xx < x + w:
            line(c, xx + rng.uniform(-1.0, 1.0), y, xx + rng.uniform(-1.0, 1.0), y + h,
                 lw * rng.uniform(0.72, 1.15), col, a * rng.uniform(0.6, 1.0), pressure=False)
            xx += step


def gold_dust(c, seed, count, cx=640, cy=270, rx=520, ry=190, drift=0.0, a=185):
    """Suspended micro-flecks of shimmering zari dust around bare rice paper."""
    rng = random.Random(seed)
    for i in range(count):
        bx = cx + rng.uniform(-rx, rx) + sin(drift * 0.8 + i) * 14
        by = cy + rng.uniform(-ry, ry) + cos(drift * 0.6 + i * 1.7) * 9
        r = rng.uniform(0.8, 2.7)
        tw = 0.55 + 0.45 * sin(drift * 2.2 + i * 1.9)
        if i % 4 == 0:
            glow(c, bx, by, r * 4.2, ZARI_MID, a * 0.25 * tw)
        dot(c, bx, by, r, r, ZARI_GLINT if i % 3 == 0 else ZARI_MID, a * tw)


def draw_shuttle(c, x, y, scale=1.0, angle=0.0, flip=False, thread_left=True):
    """Iconic wooden Kanchipuram pit-loom boat shuttle (naada) in raw sumi-e ink + zari bobbin."""
    with place(c, x, y, scale, angle, flip):
        # Soft motion shadow under boat hull
        glow(c, 0, 12, 46, CHARCOAL, 38)
        hull = (
            sk.Path()
            .moveTo(-76, 0)
            .quadTo(-46, -24, 0, -24)
            .quadTo(46, -24, 76, 0)
            .quadTo(46, 22, 0, 22)
            .quadTo(-46, 22, -76, 0)
            .close()
        )
        c.drawPath(hull, paint(0x1E1918, 244))
        c.drawPath(hull, paint(INK, 255, 3.6, pressure=True))
        # Polished wood ridge highlight
        line(c, -60, -7, 58, -7, 1.5, 0x8A7A68, 120, pressure=False)
        # Brass iron tip caps
        poly(c, [(-78, 0), (-64, -7), (-64, 7)], ZARI_MID, 235)
        poly(c, [(78, 0), (64, -7), (64, 7)], ZARI_MID, 235)
        # Hollow bobbin cavity
        box(c, -30, -10, 60, 20, 0x0A0808, 245)
        # Wound molten gold zari pirn/bobbin inside
        glow(c, 0, 0, 26, ZARI_MID, 95)
        box(c, -22, -6.5, 44, 13, ZARI_DARK, 250)
        for sx in range(-18, 20, 4):
            line(c, sx, -6.5, sx + 2, 6.5, 1.6, ZARI_GLINT if sx % 8 == 0 else ZARI_MID, 240, pressure=False)
        # Small brass eyelet releasing the single gold thread
        ex = -12 if thread_left else 12
        dot(c, ex, 13, 3.2, 3.2, ZARI_GLINT, 255)


def draw_temple_tooth(c, cx, base_y, width, height, col=INK, gold_outline=True, a=240):
    """Iconic serrated Kanchipuram temple-border spire (rekku / vairaoosi)."""
    hw = width * 0.5
    pts = [(cx - hw, base_y), (cx, base_y - height), (cx + hw, base_y)]
    poly(c, pts, col, a, w=1.6, edge=INK, pressure=True)
    # Fine horizontal weave hatching inside each temple peak
    steps = max(3, int(height / 8))
    for i in range(1, steps):
        u = i / steps
        yy = base_y - height * u
        sw = hw * (1.0 - u)
        line(c, cx - sw + 1, yy, cx + sw - 1, yy, 0.85,
             ZARI_MID if gold_outline and i % 2 == 0 else PAPER_WARM, 135 if i % 2 == 0 else 58, pressure=False)
    if gold_outline:
        line(c, cx - hw, base_y, cx, base_y - height, 1.6, ZARI_MID, 225, pressure=False)
        line(c, cx, base_y - height, cx + hw, base_y, 1.6, ZARI_GLINT, 215, pressure=False)
        dot(c, cx, base_y - height - 4, 2.2, 2.2, ZARI_GLINT, 245)


def draw_gopuram(c, cx, base_y, scale=1.0, progress=1.0, ink_col=INK, a=240):
    """Monumental tiered Kanchipuram temple gopuram emerging from ink weave & gold lines."""
    if progress <= 0.02:
        return
    with place(c, cx, base_y, scale):
        tiers = [
            (180, 0, 56),
            (156, 56, 44),
            (132, 100, 38),
            (108, 138, 34),
            (84, 172, 30),
            (64, 202, 26),
        ]
        # Tier by tier reveal from bottom to kalasam
        for idx, (tw, y0, th) in enumerate(tiers):
            tp = max(0.0, min(1.0, (progress - idx * 0.11) / 0.25))
            if tp <= 0.01:
                continue
            ht = th * ease(tp)
            hw = tw * 0.5
            pts = [(-hw, -y0), (hw, -y0), (hw * 0.9, -y0 - ht), (-hw * 0.9, -y0 - ht)]
            poly(c, pts, ink_col, a * 0.92, w=2.2, edge=INK, pressure=True)
            # Crisp miniature carved pilasters + zari cornice
            line(c, -hw - 4, -y0 - ht, hw + 4, -y0 - ht, 2.4, ZARI_MID, 235 * tp, pressure=False)
            cols = max(3, int(tw / 24))
            for k in range(cols + 1):
                px = lerp(-hw * 0.78, hw * 0.78, k / cols)
                line(c, px, -y0 - 3, px, -y0 - ht + 4, 1.3,
                     ZARI_GLINT if k % 2 == 0 else PAPER_WARM, 125 * tp, pressure=False)
            # Little corner kudu roof finials
            for side in (-1, 1):
                blade(c, side * hw * 0.92, -y0 - ht, side * (hw * 1.03), -y0 - ht - 6,
                      side * (hw * 0.96), -y0 - ht - 12, 3.0, ink_col, int(a * tp))
        # Barrel-vaulted sala crown & golden kalasams
        top_p = max(0.0, min(1.0, (progress - 0.68) / 0.28))
        if top_p > 0.01:
            top_y = -228
            crown = (
                sk.Path()
                .moveTo(-34, top_y)
                .quadTo(-30, top_y - 26 * ease(top_p), 0, top_y - 28 * ease(top_p))
                .quadTo(30, top_y - 26 * ease(top_p), 34, top_y)
                .close()
            )
            c.drawPath(crown, paint(ink_col, a * top_p))
            c.drawPath(crown, paint(ZARI_MID, 240 * top_p, 1.8, pressure=False))
            for kx in (-18, -9, 0, 9, 18):
                ky = top_y - 28 * ease(top_p)
                h = 14 if kx == 0 else 10
                line(c, kx, ky, kx, ky - h, 2.0, ZARI_GLINT, 245 * top_p, pressure=False)
                dot(c, kx, ky - h - 2.5, 2.5 if kx == 0 else 1.8, 2.5 if kx == 0 else 1.8, ZARI_GLINT, 250 * top_p)
        # Central dark doorway arch glowing subtly gold inside
        door_p = max(0.0, min(1.0, progress / 0.35))
        if door_p > 0.05:
            glow(c, 0, -24, 34, ZARI_MID, 110 * door_p)
            box(c, -16, -46 * door_p, 32, 46 * door_p, PAPER, 230 * door_p)
            line(c, -16, 0, -16, -46 * door_p, 1.8, ZARI_MID, 235 * door_p, pressure=False)
            line(c, 16, 0, 16, -46 * door_p, 1.8, ZARI_MID, 235 * door_p, pressure=False)
            line(c, -18, -46 * door_p, 18, -46 * door_p, 2.2, ZARI_GLINT, 235 * door_p, pressure=False)


def draw_lotus(c, cx, cy, scale=1.0, bloom=1.0, angle=0.0, a=240):
    """Elegant sumi-e lotus motif rimmed in molten zari gold."""
    if bloom <= 0.02:
        return
    with place(c, cx, cy, scale, angle):
        glow(c, 0, 0, 68 * bloom, ZARI_MID, 75 * bloom)
        # Outer ink-washed petals (plump rounded sumi-e lotus silhouette)
        for i in range(8):
            ang = i * (pi / 4) - pi / 2
            spread = 0.42 + 0.14 * bloom
            r = 54 * ease(bloom)
            tx = cos(ang) * r
            ty = sin(ang) * r
            lx = cos(ang - spread) * r * 0.72
            ly = sin(ang - spread) * r * 0.72
            rx = cos(ang + spread) * r * 0.72
            ry = sin(ang + spread) * r * 0.72
            petal = (
                sk.Path().moveTo(0, 0)
                .quadTo(lx, ly, tx, ty)
                .quadTo(rx, ry, 0, 0)
                .close()
            )
            c.drawPath(petal, paint(INK if i % 2 == 0 else CHARCOAL, a * 0.88 * bloom))
            c.drawPath(petal, paint(ZARI_MID, 232 * bloom, 1.55, pressure=False))
            line(c, cos(ang) * 9, sin(ang) * 9, tx * 0.82, ty * 0.82, 0.85, ZARI_GLINT, 175 * bloom, pressure=False)
        # Inner luminous petal ring
        for i in range(8):
            ang = i * (pi / 4) - pi / 2 + pi / 8
            r = 32 * ease(bloom)
            tx, ty = cos(ang) * r, sin(ang) * r
            lx, ly = cos(ang - 0.48) * r * 0.72, sin(ang - 0.48) * r * 0.72
            rx, ry = cos(ang + 0.48) * r * 0.72, sin(ang + 0.48) * r * 0.72
            petal = sk.Path().moveTo(0, 0).quadTo(lx, ly, tx, ty).quadTo(rx, ry, 0, 0).close()
            c.drawPath(petal, paint(PAPER, 238 * bloom))
            c.drawPath(petal, paint(ZARI_DARK, 224 * bloom, 1.35, pressure=False))
        # Seed pod core in radiant gold
        dot(c, 0, 0, 9.5 * bloom, 9.5 * bloom, ZARI_DARK, 245 * bloom)
        dot(c, 0, 0, 6.2 * bloom, 6.2 * bloom, ZARI_GLINT, 245 * bloom)
        for i in range(10):
            ang = i * (2 * pi / 10)
            dot(c, cos(ang) * 14 * bloom, sin(ang) * 14 * bloom, 1.4, 1.4, ZARI_GLINT, 220 * bloom)


def draw_seal_stamp(c, x, y, size=46, char="கா", a=235):
    """Authentic vermilion-red woodblock artisan seal tucked delicately in negative space."""
    pad = size * 0.09
    r = size * 0.14
    p = c.p
    p.save()
    p.setOpacity(max(0.0, min(1.0, a / 255.0)))
    p.setPen(Qt.NoPen)
    p.setBrush(QColor.fromRgba(argb(SEAL_RED, 255)))
    p.drawRoundedRect(QRectF(x - size * 0.5, y - size * 0.5, size, size), r, r)
    p.setBrush(Qt.NoBrush)
    p.setPen(QColor.fromRgba(argb(PAPER, 205)))
    pen = p.pen()
    pen.setWidthF(1.6)
    p.setPen(pen)
    p.drawRoundedRect(QRectF(x - size * 0.5 + pad, y - size * 0.5 + pad, size - 2 * pad, size - 2 * pad), r * 0.7, r * 0.7)
    p.restore()
    text_center(c, char, x, y + 1, tamil_font(), size * 0.42, PAPER, a / 255.0, bold=True)


def text_center(c, text, x, y, family, size, rgb=INK, a=1.0,
                bold=False, tracking=0.0, shadow=0, shadow_y=1.4):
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
        p.setOpacity(max(0.0, min(1.0, a * 0.6)))
        p.setPen(QColor.fromRgba(shadow))
        p.drawText(QPointF(dx, dy + shadow_y), text)
    p.setOpacity(max(0.0, min(1.0, a)))
    p.setPen(QColor.fromRgba(argb(rgb, 255)))
    p.drawText(QPointF(dx, dy), text)
    p.restore()


def vignette(c, rgb=0x2A2218, strength=42):
    g = sk.GradientShader.MakeRadial(
        (640, 270), 860,
        [argb(rgb, 0), argb(rgb, strength * 0.28), argb(rgb, strength)],
        [0.54, 0.84, 1.0],
    )
    c.drawRect(sk.Rect.MakeWH(1280, 540), paint(g))


def fade(c, amount: float, rgb: int = PAPER):
    if amount > 0.002:
        box(c, 0, 0, 1280, 540, rgb, min(255, amount * 255))
