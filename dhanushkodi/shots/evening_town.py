"""D02 (180–389): Golden Coromandel dusk over the lively little port town of Dhanushkodi."""
from math import cos, pi, sin
import random

from xcm.engine import canvas as sk
from dhanushkodi.paint import (AMBER, INK, LANTERN, blend, bloom, box, dot, fade,
                               glow, line, mist_band, paint, palmyra_palm, phase,
                               place, poly, sky, vignette, wash)


def _bird(c, x, y, s, fl, a=215):
    wy = sin(fl) * 8 * s
    p = sk.Path().moveTo(x - 14 * s, y + wy).quadTo(x - 6 * s, y - 7 * s, x, y).quadTo(x + 6 * s, y - 7 * s, x + 14 * s, y + wy)
    c.drawPath(p, paint(0x1B1820, a, max(1.1, 1.8 * s)))


def draw(c, n: int):
    local = n - 180
    t = local / 210.0

    # Luminous amber-apricot dusk sky fading to cool slate sea horizon
    sky(c, 0xE6D8C5, 0xF0C994, 0xE8955A, 0xBA5A3C, 0x2F2938, positions=(0.0, 0.34, 0.56, 0.68, 1.0))

    # Setting coastal sun with rich glowing halo
    sx, sy = 760 - t * 18, 258 + t * 28
    glow(c, sx, sy, 280, 0xF4A552, 95)
    glow(c, sx, sy, 135, 0xE86336, 125)
    dot(c, sx, sy, 62, 62, wash((sx, sy - 62), (sx, sy + 62), 0xF7BD63, 0xD74D2E), 238)

    # Drifting warm cloud bands
    for i, (cx, cy, cw, ch, spd) in enumerate(((260, 124, 340, 22, 0.25), (960, 152, 380, 24, 0.2), (620, 196, 260, 16, 0.3))):
        mist_band(c, (cx - local * spd) % 1500 - 110, cy, cw, ch, 0x573636, 20 + i, a=52)

    # Calm twin sea below horizon
    hy = 342
    box(c, 0, hy, 1280, 200, wash((0, hy), (0, 540), 0xA85842, 0x413548, 0x1A1E2D, positions=(0.0, 0.32, 1.0)), 255)
    # Sun shimmer column
    rng = random.Random(22)
    for row in range(18):
        u = row / 17
        ry = hy + 6 + u * u * 182
        hw = (42 + u * 120) * rng.uniform(0.65, 1.15)
        ox = sin(local * 0.06 + row) * 10
        line(c, sx - hw + ox, ry, sx + hw + ox, ry, 1.2 + u * 2.2, blend(0xFFE5A4, 0xE26A3C, u * 0.7), 165 - u * 95)

    # Narrow sandy pier / town embankment running across the midground
    poly(c, [(-20, 368), (1300, 368), (1300, 344), (920, 336), (520, 332), (180, 338), (-20, 346)], 0x1D1A21, 245)

    # Charming coral-stone port houses, Dhanushkodi station & distant church spire
    buildings = (
        (110, 342, 68, 30, True),
        (195, 340, 52, 24, False),
        (270, 338, 128, 42, True),   # Main arched railway station
        (428, 336, 48, 22, False),
        (510, 335, 62, 28, True),
        (985, 340, 58, 32, False),
        (1062, 342, 86, 36, True),
    )
    for bx, by, bw, bh, pitched in buildings:
        box(c, bx, by - bh, bw, bh, 0x17141A, 248)
        if pitched:
            poly(c, [(bx - 6, by - bh), (bx + bw * 0.5, by - bh - 18), (bx + bw + 6, by - bh)], 0x120F15, 250)
        # Warm glowing harbor/home windows reflected softly into the dark water
        cols = max(1, bw // 26)
        for j in range(cols):
            wx = bx + 12 + j * (bw - 20) / max(1, cols)
            fl = 0.85 + 0.15 * sin(local * 0.11 + bx + j)
            glow(c, wx + 4, by - bh * 0.45, 16, LANTERN, 72 * fl)
            box(c, wx, by - bh * 0.55, 8, 9, 0xFFD27A, 232 * fl)
            # Reflected gold streak in water below
            line(c, wx + 4, 372, wx + 4 + sin(local * 0.08 + j) * 3, 412 + (j % 2) * 14, 2.2, AMBER, 58 * fl)

    # Distant intact church spire silhouette rising cleanly against the sunset
    poly(c, [(585, 336), (602, 266), (618, 266), (636, 336)], 0x18151C, 245)
    line(c, 610, 266, 610, 242, 2.4, 0x18151C, 245)
    line(c, 603, 252, 617, 252, 2.0, 0x18151C, 245)

    # Gentle wooden jetty stretching into the water with glowing pier lamps
    poly(c, [(785, 366), (1040, 410), (1040, 418), (780, 374)], 0x171419, 235)
    for lx in (820, 895, 975):
        ly = 372 + (lx - 785) * 0.16
        line(c, lx, ly, lx, ly - 22, 1.8, 0x141218, 245)
        glow(c, lx, ly - 23, 24, LANTERN, 125)
        dot(c, lx, ly - 23, 3.0, 3.0, 0xFFF3C6, 250)
        line(c, lx, ly + 8, lx, ly + 52, 2.4, AMBER, 72)

    # Swaying coastal palmyra silhouettes rooted solidly on the embankment
    wind = 0.12 + 0.08 * sin(local * 0.04)
    poly(c, [(-20, 404), (138, 396), (176, 366), (-20, 366)], 0x16141A, 245)
    poly(c, [(1152, 366), (1300, 366), (1300, 406), (1182, 398)], 0x16141A, 245)
    palmyra_palm(c, 48, 392, 168, 0.16, wind, seed=201)
    palmyra_palm(c, 84, 386, 132, -0.08, wind, seed=202)
    palmyra_palm(c, 1212, 394, 178, -0.18, wind, seed=203)

    # Small anchored fishing boat gently bobbing
    bob = sin(local * 0.07) * 2.5
    poly(c, [(310, 434 + bob), (376, 434 + bob), (362, 446 + bob), (322, 446 + bob)], 0x141218, 240)
    line(c, 342, 434 + bob, 344, 404 + bob, 1.8, 0x141218, 235)

    # Seabirds arcing silently across the gold sky
    for bx, by, s, spd, ph in ((180, 148, 0.85, 0.7, 0.0), (225, 138, 0.65, 0.7, 1.2), (1020, 165, 0.72, -0.6, 0.6)):
        _bird(c, (bx + local * spd) % 1380 - 50, by + sin(local * 0.04 + ph) * 9, s, local * 0.19 + ph)

    vignette(c, 0x17111A, 82)
    fade(c, 1.0 - phase(n, 180, 204), 0xEEDBBC)
    fade(c, phase(n, 368, 389), 0x20283B)
