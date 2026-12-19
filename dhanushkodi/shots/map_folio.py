"""D01 (0–179): Sumi-e sea-chart scroll tracing Pamban to Dhanushkodi in wet ink & vermilion."""
from math import cos, pi, sin

from xcm.engine import canvas as sk
from dhanushkodi.paint import (INK, PAPER, VERMILION, box, dot, drag, ease, fade,
                               glow, ink_bank, line, loaded, paint, phase, place,
                               rice_paper, serif_font, spray, sweep, tamil_font,
                               text_center, vignette)


def draw(c, n: int):
    # Bright raw rice paper with faint pigment-granulated sepia sea wash
    rice_paper(c, PAPER, 0xA8A096, 48, seed=1)
    ink_bank(c, 220, 400, 620, 260, 0x9CA6AD, 2, a=42)
    ink_bank(c, 1020, 140, 680, 280, 0xB8B0A6, 3, a=38)

    # Faint sumi-e compass rays radiating from Pamban
    cx, cy = 400, 270
    rose_a = phase(n, 4, 34) * 34
    for i in range(16):
        ang = i * pi / 8
        line(c, cx, cy, cx + cos(ang) * 760, cy + sin(ang) * 760, 0.75, 0x6A645E, rose_a, pressure=False)
    for r in (92, 174, 262):
        dot(c, cx, cy, r, r, 0x6A645E, rose_a * 0.9, w=0.85, pressure=False)

    # Sweeping calligraphic brush stroke representing the narrow Pamban–Dhanushkodi spit!
    spit_p = phase(n, 8, 56)
    if spit_p > 0.01:
        total = 40
        limit = max(3, int(total * spit_p))
        knots = []
        for i in range(limit):
            u = i / (total - 1)
            px = -20 + u * 1005
            py = 268 + u * 34 + sin(u * pi * 2.1) * 7
            rad = (28 * (1 - u * 0.74) + 5) * (0.9 + 0.14 * sin(u * 20))
            knots.append((px, py, rad))
        loaded(c, knots, INK, 220, 101, dry=11)
        spray(c, 102, 520, 288, 280, 40, 44, 3.6, 0x262228, 115)

        text_center(c, "BAY OF BENGAL", 860, 212, serif_font(), 10.5, 0x4A535C, a=spit_p * 0.72, tracking=5.0)
        text_center(c, "INDIAN OCEAN", 430, 404, serif_font(), 10.5, 0x4A535C, a=spit_p * 0.72, tracking=5.0)

    # Surgical vermilion rail-dots marching out across the ink spit
    rail_p = phase(n, 24, 92)
    if rail_p > 0.01:
        total = 32
        for i in range(int(total * rail_p)):
            u = i / total
            rx = 180 + u * 780
            ry = 266 + u * 36 + sin(u * pi * 2.1) * 7
            dot(c, rx, ry, 2.9, 2.1, VERMILION, 235)
        u = (max(1, int(total * rail_p)) - 1) / total
        tx = 180 + u * 780
        ty = 266 + u * 36 + sin(u * pi * 2.1) * 7
        glow(c, tx, ty, 24, VERMILION, 140)
        dot(c, tx, ty, 4.6, 4.6, VERMILION, 250)

    if phase(n, 36, 62) > 0.01:
        a = phase(n, 36, 62)
        dot(c, 395, 272, 4.0, 4.0, PAPER, 245 * a)
        line(c, 395, 266, 395, 218, 1.2, INK, 200 * a, pressure=False)
        text_center(c, "PAMBAN", 395, 202, serif_font(), 9.4, INK, a=a * 0.9, tracking=2.8)
    if phase(n, 74, 102) > 0.01:
        a = phase(n, 74, 102)
        glow(c, 962, 302, 26, VERMILION, 110 * a)
        dot(c, 962, 302, 4.8, 4.8, VERMILION, 250 * a)
        text_center(c, "DHANUSHKODI", 962, 336, serif_font(), 9.6, 0x8F221B, a=a * 0.94, tracking=2.8)

    ta = phase(n, 28, 70)
    if ta > 0.01:
        dy = (1 - ease(ta)) * 10
        text_center(c, "தனுஷ்கோடி", 640, 104 + dy, tamil_font(), 58, INK, a=ta)
        text_center(c, "THE LAST TRAIN TO THE SEA  ·  DECEMBER 22, 1964", 640, 166 + dy * 0.5, serif_font(), 12.0, 0x9C261F, a=ta * 0.92, tracking=4.0)

    # Hand-stamped vermilion seal
    sa = phase(n, 64, 92)
    if sa > 0.01:
        with place(c, 1170, 96, 1.0):
            box(c, -22, -22, 44, 44, VERMILION, 232 * sa)
            c.drawRect(sk.Rect.MakeXYWH(-17, -17, 34, 34), paint(PAPER, 215 * sa, 1.2, pressure=False))
            text_center(c, "த", 0, 1, tamil_font(), 19, PAPER, a=sa)

    text_center(c, "Train #653  ·  Pamban — Dhanushkodi Passenger", 640, 462, serif_font(), 10.5, 0x4A433E, a=phase(n, 84, 116) * 0.82, tracking=2.4)
    vignette(c, 0x352E28, 44)
    fade(c, 1.0 - phase(n, 0, 18), PAPER)
    fade(c, phase(n, 160, 179), PAPER)
