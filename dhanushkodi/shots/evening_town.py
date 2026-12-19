"""D02 (180–389): Sumi-e evening port town on bare rice paper with one vermilion sun."""
from math import cos, pi, sin
import random

from xcm.engine import canvas as sk
from dhanushkodi.paint import (AMBER, INK, PAPER, VERMILION, blade, box, dot,
                               fade, glow, ink_bank, line, loaded, mist_band,
                               paint, palmyra_palm, phase, poly, rice_paper,
                               spray, sweep, vignette)


def _bird(c, x, y, s, fl):
    wy = sin(fl) * 8 * s
    blade(c, x - 14 * s, y + wy, x - 6 * s, y - 6 * s, x, y, 1.8 * s, INK, 225)
    blade(c, x, y, x + 6 * s, y - 6 * s, x + 14 * s, y + wy, 1.8 * s, INK, 225)


def draw(c, n: int):
    local = n - 180
    t = local / 210.0

    # Raw luminous rice paper — vast negative space above the town!
    rice_paper(c, 0xFAF6EE, 0xBDB6AC, 52, seed=2)

    # Single bold vermilion sumi-e sun hanging cleanly over raw paper
    sx, sy = 768 - t * 18, 250 + t * 22
    glow(c, sx, sy, 185, 0xE86C3A, 64)
    dot(c, sx, sy, 58, 58, VERMILION, 226)
    spray(c, 205, sx, sy, 76, 58, 24, 3.0, 0x9E261E, 72)

    # Granulated broken ink-cloud ribbons drifting calmly across rice paper
    ink_bank(c, 280 - local * 0.25, 130, 520, 110, 0x8A8580, 1, a=62)
    ink_bank(c, 980 - local * 0.18, 155, 560, 120, 0x7A746E, 2, a=56)

    # Sweeping sumi-e horizon wash for calm twin ocean (soft grey-indigo, NOT flat box!)
    sweep(c, (-40, 344, 320, 338, 960, 348, 1320, 342), 26, 0x4E5660, 145, 211)
    for k in range(6):
        wy = 368 + k * 24
        sweep(c, (-40, wy, 360 + sin(local * 0.04 + k) * 30, wy + 5, 880, wy - 4, 1320, wy + 2),
              10 + k * 2.2, 0x3D4550 if k % 2 else 0x8B8F96, 62 + k * 8, 220 + k)
    # Vermilion sun reflection brushed vertically across wet water
    for r in range(11):
        u = r / 10
        ry = 358 + u * 145
        hw = (28 + u * 72) * (0.65 + 0.35 * sin(r * 1.9 + local * 0.08))
        line(c, sx - hw, ry, sx + hw, ry, 2.2 + u * 1.8, VERMILION, 148 - u * 90, pressure=True)

    # Brushed land embankment carrying the port town
    loaded(c, [(-20 + i * 70, 342 + sin(i * 0.7) * 2.5, 11.5) for i in range(20)], INK, 240, 231, dry=9)
    spray(c, 232, 640, 348, 520, 18, 60, 3.2, INK, 110)

    # Hand-brushed coral-stone houses, station & church spire with pressure outlines
    buildings = (
        (110, 340, 68, 30, True), (196, 339, 52, 23, False),
        (272, 338, 130, 42, True), (430, 337, 48, 22, False),
        (512, 336, 62, 28, True), (985, 340, 58, 32, False), (1064, 342, 86, 36, True),
    )
    for bx, by, bw, bh, pitched in buildings:
        box(c, bx, by - bh, bw, bh, 0x1A171C, 232)
        c.drawRect(sk.Rect.MakeXYWH(bx, by - bh, bw, bh), paint(INK, 250, 3.2, pressure=True))
        if pitched:
            poly(c, [(bx - 8, by - bh), (bx + bw * 0.5, by - bh - 18), (bx + bw + 8, by - bh)], INK, 248, w=2.8)
        cols = max(1, bw // 26)
        for j in range(cols):
            wx = bx + 12 + j * (bw - 20) / max(1, cols)
            glow(c, wx + 4, by - bh * 0.45, 16, AMBER, 78)
            box(c, wx, by - bh * 0.55, 8, 9, 0xF5BE58, 242)
            line(c, wx + 4, 360, wx + 4, 412, 2.0, AMBER, 68, pressure=False)

    # Church spire drawn with tapered calligraphic strokes
    poly(c, [(585, 336), (602, 266), (618, 266), (636, 336)], INK, 242, w=3.2)
    blade(c, 610, 266, 610, 252, 610, 240, 2.6, INK, 250)
    blade(c, 602, 252, 610, 252, 618, 252, 2.2, INK, 245)

    # Wooden pier stretching into the water with glowing amber lamps
    loaded(c, [(785, 364, 5.5), (912, 388, 4.5), (1042, 412, 3.5)], INK, 235, 244, dry=5)
    for lx in (820, 895, 975):
        ly = 370 + (lx - 785) * 0.17
        line(c, lx, ly, lx, ly - 22, 1.9, INK, 245)
        glow(c, lx, ly - 23, 24, AMBER, 130)
        dot(c, lx, ly - 23, 3.0, 3.0, 0xFFF3C6, 255)

    # Calligraphic palmyra palms rooted cleanly on wet ink earth mounds
    wind = 0.14 + 0.08 * sin(local * 0.04)
    poly(c, [(-20, 404), (146, 396), (176, 356), (-20, 356)], INK, 232)
    poly(c, [(1148, 356), (1300, 356), (1300, 404), (1182, 396)], INK, 232)
    palmyra_palm(c, 50, 390, 170, 0.16, wind, seed=201)
    palmyra_palm(c, 88, 384, 134, -0.08, wind, seed=202)
    palmyra_palm(c, 1214, 392, 180, -0.18, wind, seed=203)

    # Tiny brushed fishing boat & gliding ink birds
    bob = sin(local * 0.07) * 2.5
    poly(c, [(310, 434 + bob), (376, 434 + bob), (362, 446 + bob), (322, 446 + bob)], INK, 238, w=2.2)
    line(c, 342, 434 + bob, 344, 404 + bob, 1.8, INK, 235)
    for bx, by, s, spd, ph in ((180, 148, 0.85, 0.7, 0.0), (225, 138, 0.65, 0.7, 1.2), (1020, 165, 0.72, -0.6, 0.6)):
        _bird(c, (bx + local * spd) % 1380 - 50, by + sin(local * 0.04 + ph) * 9, s, local * 0.19 + ph)

    vignette(c, 0x352E28, 46)
    fade(c, 1.0 - phase(n, 180, 200), PAPER)
    fade(c, phase(n, 370, 389), 0xEAE6E0)
