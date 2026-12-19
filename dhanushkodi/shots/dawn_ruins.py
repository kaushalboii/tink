"""D09 (1680–1859): Ghost town at dawn — ruined coral-stone church & tracks entering the sea."""
from math import cos, pi, sin
import random

from xcm.engine import canvas as sk
from dhanushkodi.paint import (FOAM, INK, PAPER, bloom, box, dot,
                               draw_church_ruin, dry_sweep, fade, glow, line,
                               mist_band, paint, phase, poly, sky, vignette,
                               wash)


def _seabird(c, x, y, s, fl):
    wy = sin(fl) * 7.5 * s
    p = sk.Path().moveTo(x - 14 * s, y + wy).quadTo(x - 6 * s, y - 6 * s, x, y).quadTo(x + 6 * s, y - 6 * s, x + 14 * s, y + wy)
    c.drawPath(p, paint(0x28363B, 210, max(1.0, 1.7 * s)))


def draw(c, n: int):
    local = n - 1680
    t = local / 180.0

    # Bleached, crystalline turquoise-ivory dawn sky of modern Dhanushkodi
    sky(c, 0xDCEAEF, 0xEDF1EA, 0xF7E9D2, 0xCFE3E6, positions=(0.0, 0.36, 0.62, 1.0))

    # Gentle pale sunrise right behind the ruined arched doorway
    sx, sy = 445, 294 - t * 14
    glow(c, sx, sy, 270, 0xFFF2CC, 138)
    dot(c, sx, sy, 52, 52, 0xFFF8E0, 225)

    # Whisper-soft morning mist ribbons
    mist_band(c, 320 + local * 0.2, 276, 540, 24, 0xF8F4EC, 901, a=76)
    mist_band(c, 920 - local * 0.16, 288, 620, 28, 0xEDF4F5, 902, a=68)

    # Calm endless turquoise Bay of Bengal meeting the white sandbar
    hy = 328
    box(c, 0, hy, 1280, 212, wash((0, hy), (0, 540), 0x89C0C8, 0x4E8E99, 0x295E6A, positions=(0.0, 0.42, 1.0)), 255)
    # Soft sparkling dawn reflection path
    for row in range(14):
        u = row / 13
        ry = hy + 6 + u * 185
        hw = 26 + u * 86
        line(c, sx - hw, ry, sx + hw, ry, 1.2 + u * 1.4, 0xFFF7DC, 125 - u * 72)

    # Smooth bleached white sand spit curving gently into the shallow sea
    sand = (
        sk.Path()
        .moveTo(-20, 560).lineTo(-20, 352)
        .cubicTo(240, 344, 520, 354, 790, 386)
        .cubicTo(940, 404, 1080, 434, 1300, 472)
        .lineTo(1300, 560).close()
    )
    c.drawPath(sand, paint(wash((0, 350), (0, 540), 0xEAE0CE, 0xCFC3B0, 0x9CA4A4), 255))

    # Gentle animated shoreline tide foam lapping rhythmically over the sand
    tide = sin(local * 0.06) * 8
    foam_p = (
        sk.Path()
        .moveTo(640, 368 + tide)
        .cubicTo(840, 394 + tide, 1060, 430 + tide * 0.6, 1300, 466 + tide * 0.4)
    )
    c.drawPath(foam_p, paint(FOAM, 185, 4.2))
    c.drawPath(foam_p, paint(0xFFFFFF, 115, 1.4))

    # Iconic roofless coral-stone arched church ruin silhouetted against dawn light!
    # Soft long golden morning shadow across the bleached sand
    poly(c, [(376, 368), (516, 368), (290, 408), (168, 402)], 0x9C9488, 92)
    draw_church_ruin(c, 445, 368, 1.18, rgb=0x2B3338, rim=0xFFF0D4, a=245)
    # Subtle dry-brush sand ripples across foreground beach
    for i in range(4):
        sy_r = 424 + i * 26
        dry_sweep(c, [(40 + j * 55, sy_r + sin(j * 0.7 + i) * 4) for j in range(10)], 6, 0xB8AC99, 930 + i, a=85, strands=3)

    # Quiet ruined station wall stump further back
    poly(c, [(685, 376), (685, 336), (748, 332), (762, 344), (762, 376)], 0x3D494E, 210)
    dot(c, 718, 356, 8, 11, 0xDAEAEF, 195)

    # Unforgettable motif: half-buried railway tracks curving straight into the turquoise sea!
    rail_l = sk.Path().moveTo(220, 558).cubicTo(480, 474, 720, 424, 1040, 386)
    rail_r = sk.Path().moveTo(320, 560).cubicTo(540, 480, 755, 428, 1055, 388)
    # Rotted wooden sleepers peeking out of sand & shallow tide
    for i in range(18):
        u = i / 17
        q = 1 - u
        x0 = q**2 * 220 + 2 * q * u * 500 + u**2 * 1040
        y0 = q**2 * 558 + 2 * q * u * 470 + u**2 * 386
        x1 = q**2 * 320 + 2 * q * u * 560 + u**2 * 1055
        y1 = q**2 * 560 + 2 * q * u * 476 + u**2 * 388
        a = max(35, 225 - u * 165)
        line(c, x0, y0, x1, y1, max(1.6, 7.5 - u * 5.2), 0x3A2E25, a)
    c.drawPath(rail_l, paint(0x3B2E26, 225, 3.6))
    c.drawPath(rail_r, paint(0x3B2E26, 225, 3.6))
    # Morning sea-tint softening the submerged tips
    c.drawPath(rail_l, paint(0x88BCC6, 92, 1.3))

    # Three lone peaceful seabirds circling over the quiet ruins
    for bx, by, s, spd, ph in ((740, 152, 0.9, 0.65, 0.0), (795, 138, 0.68, 0.62, 1.4), (920, 176, 0.56, -0.5, 0.7)):
        _seabird(c, bx + local * spd, by + sin(local * 0.04 + ph) * 8, s, local * 0.16 + ph)

    vignette(c, 0x1D2E34, 58)
    fade(c, 1.0 - phase(n, 1680, 1708), 0xE7F0F0)
    fade(c, phase(n, 1838, 1859), PAPER)
