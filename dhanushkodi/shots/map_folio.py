"""D01 (0–179): Opening sea-chart folio tracing the narrow Pamban–Dhanushkodi spit."""
from math import cos, pi, sin
import random

from xcm.engine import canvas as sk
from dhanushkodi.paint import (CRIMSON, INK, PAPER, bloom, box, dot, dry_sweep,
                               ease, fade, glow, line, paint, phase, place, poly,
                               serif_font, sky, tamil_font, text_center, vignette)


def draw(c, n: int):
    # Aged nautical parchment chart fading softly toward blue-grey coastal corners
    sky(c, 0xE6D8BD, 0xF3E8D3, 0xDECBA8, positions=(0.0, 0.5, 1.0))
    bloom(c, 190, 110, 180, 0xB89F7B, 11, a=34)
    bloom(c, 1080, 420, 210, 0x8FA3AB, 12, a=38)

    # Subtle cartographic compass rose lines radiating from Pamban
    cx, cy = 640, 268
    rose_a = phase(n, 4, 34) * 44
    for i in range(16):
        ang = i * pi / 8
        line(c, cx, cy, cx + cos(ang) * 680, cy + sin(ang) * 680, 0.7 if i % 2 else 1.0, 0x7A654A, rose_a * (0.6 if i % 2 else 1.0))
    for r in (96, 178, 268):
        dot(c, cx, cy, r, r, 0x7A654A, rose_a * 0.9, w=0.9)

    # Stylized border frame
    ba = phase(n, 0, 24) * 78
    c.drawRect(sk.Rect.MakeXYWH(44, 30, 1192, 480), paint(0x634E36, ba, 1.2))
    c.drawRect(sk.Rect.MakeXYWH(52, 38, 1176, 464), paint(0x634E36, ba * 0.65, 0.7))

    # Ink-washed narrow Rameswaram / Dhanushkodi land spit between two seas
    spit_a = phase(n, 10, 52)
    if spit_a > 0.01:
        spit = (
            sk.Path()
            .moveTo(-20, 224).cubicTo(160, 210, 290, 232, 450, 242)
            .cubicTo(610, 250, 770, 260, 965, 292)
            .cubicTo(1005, 300, 1002, 314, 955, 314)
            .cubicTo(780, 308, 600, 294, 445, 298)
            .cubicTo(270, 302, 130, 326, -20, 312).close()
        )
        c.drawPath(spit, paint(0x4A4136, 195 * spit_a))
        c.drawPath(spit, paint(0x1E1813, 210 * spit_a, 1.6))

        # Subtle sea labels north & south of the spit (clean spacing below title)
        text_center(c, "BAY OF BENGAL", 860, 212, serif_font(), 10.5, 0x3D4C54, a=spit_a * 0.68, tracking=5.0, shadow=0)
        text_center(c, "INDIAN OCEAN", 430, 404, serif_font(), 10.5, 0x3D4C54, a=spit_a * 0.68, tracking=5.0, shadow=0)

    # Animated dotted red railway line marching out across the sandbar toward Dhanushkodi
    rail_p = phase(n, 24, 92)
    if rail_p > 0.01:
        total = 32
        limit = int(total * rail_p)
        for i in range(limit):
            u = i / total
            rx = 180 + u * 780
            ry = 258 + u * 44 + sin(u * pi * 2) * 5
            dot(c, rx, ry, 2.8, 2.0, CRIMSON, 225)
        if limit > 0:
            u = (limit - 1) / total
            tx = 180 + u * 780
            ty = 258 + u * 44 + sin(u * pi * 2) * 5
            glow(c, tx, ty, 22, CRIMSON, 145)
            dot(c, tx, ty, 4.5, 4.5, CRIMSON, 250)

    # Station marker dots at Pamban & Dhanushkodi tip
    if phase(n, 36, 62) > 0.01:
        a = phase(n, 36, 62)
        dot(c, 395, 270, 4.2, 4.2, 0x1A1614, 235 * a)
        line(c, 395, 266, 395, 224, 1.0, 0x2A221B, 175 * a)
        text_center(c, "PAMBAN", 395, 208, serif_font(), 9.2, 0x2A221B, a=a * 0.88, tracking=2.6, shadow=0)
    if phase(n, 74, 102) > 0.01:
        a = phase(n, 74, 102)
        glow(c, 962, 302, 26, CRIMSON, 105 * a)
        dot(c, 962, 302, 4.8, 4.8, CRIMSON, 245 * a)
        text_center(c, "DHANUSHKODI", 962, 334, serif_font(), 9.5, 0x7A241E, a=a * 0.92, tracking=2.6, shadow=0)

    # Hero title floating cleanly above the map
    ta = phase(n, 28, 70)
    if ta > 0.01:
        dy = (1 - ease(ta)) * 10
        text_center(c, "தனுஷ்கோடி", 640, 102 + dy, tamil_font(), 56, 0x1C1612, a=ta, shadow=0x44EAD7B8, shadow_y=2.0)
        text_center(c, "THE LAST TRAIN TO THE SEA  ·  DECEMBER 22, 1964", 640, 162 + dy * 0.5, serif_font(), 12.2, 0x7A241E, a=ta * 0.92, tracking=4.2, shadow=0)

    # Vermilion seal stamp in top-right margin
    sa = phase(n, 64, 92)
    if sa > 0.01:
        with place(c, 1170, 96, 1.0):
            box(c, -21, -21, 42, 42, CRIMSON, 220 * sa)
            c.drawRect(sk.Rect.MakeXYWH(-17, -17, 34, 34), paint(PAPER, 200 * sa, 1.2))
            text_center(c, "த", 0, 1, tamil_font(), 19, PAPER, a=sa, shadow=0)

    # Subtle bottom-center archival note
    na = phase(n, 84, 116)
    text_center(c, "Train #653  ·  Pamban — Dhanushkodi Passenger", 640, 456, serif_font(), 10.5, 0x4E3E2E, a=na * 0.78, tracking=2.4, shadow=0)

    vignette(c, 0x3D2D1E, 72)
    fade(c, 1.0 - phase(n, 0, 20), PAPER)
    fade(c, phase(n, 158, 179), 0xEEDBBC)
