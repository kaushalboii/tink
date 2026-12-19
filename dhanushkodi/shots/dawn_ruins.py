"""D09 (1680–1859): Iconic sumi-e Dhanushkodi dawn — bare paper, ruined arch & rails into sea."""
from math import sin

from xcm.engine import canvas as sk
from dhanushkodi.paint import (INK, PAPER, TURQ, blade, box, dot,
                               draw_church_ruin, dry_sweep, fade, glow,
                               ink_bank, line, loaded, paint, phase, poly,
                               rice_paper, spray, sweep, vignette)


def _seabird(c, x, y, s, fl):
    wy = sin(fl) * 7.5 * s
    blade(c, x - 14 * s, y + wy, x - 6 * s, y - 6 * s, x, y, 1.7 * s, INK, 225)
    blade(c, x, y, x + 6 * s, y - 6 * s, x + 14 * s, y + wy, 1.7 * s, INK, 225)


def draw(c, n: int):
    local = n - 1680
    t = local / 180.0

    # Vast serene ivory rice paper sky — maximum breathable stillness!
    rice_paper(c, 0xF8F5EE, 0xC4CED0, 52, seed=5)
    ink_bank(c, 320 + local * 0.2, 260, 580, 110, 0xC9D5D8, 1, a=52)
    ink_bank(c, 980 - local * 0.16, 280, 620, 120, 0xBFD0D4, 2, a=48)

    # Soft pale dawn sun glowing right behind the roofless church arch
    sx, sy = 445, 294 - t * 14
    glow(c, sx, sy, 235, 0xF5D99C, 88)
    dot(c, sx, sy, 48, 48, 0xFFF7E0, 220)

    # Calm brushed turquoise-ink sea ribbon extending right to horizon
    sweep(c, (-40, 336, 420, 332, 860, 338, 1320, 334), 18, TURQ, 135, 901)
    for k in range(6):
        wy = 352 + k * 24
        sweep(c, (620, wy, 860, wy + 5, 1120, wy - 4, 1320, wy + 2),
              18 + k * 2.5, 0x3F7F8A if k % 2 else 0x72A6AE, 122 - k * 8, 910 + k)

    # Sweeping bleached sandbar curve with wet edge
    tide = sin(local * 0.06) * 8
    sand = (
        sk.Path()
        .moveTo(-20, 560).lineTo(-20, 352)
        .cubicTo(240, 344, 520, 354, 790, 386)
        .cubicTo(940, 404, 1080, 434, 1300, 472)
        .lineTo(1300, 560).close()
    )
    c.drawPath(sand, paint(0xECE3D4, 240))
    sweep(c, (640, 368 + tide, 840, 394 + tide, 1060, 430 + tide * 0.6, 1300, 466 + tide * 0.4),
          6.5, 0xFFFFFF, 210, 919)

    # Soft inked morning shadow stretching from the church ruin
    poly(c, [(376, 368), (516, 368), (280, 412), (146, 404)], 0x9C948A, 82)
    draw_church_ruin(c, 445, 368, 1.18, rgb=INK, sky_col=0xFAF7F0, a=245)

    # Weathered ruined station wall stump
    poly(c, [(685, 376), (685, 336), (748, 332), (762, 344), (762, 376)], 0x4E545A, 200, w=2.2)
    dot(c, 718, 356, 8, 11, 0xF5F2EA, 240)

    # Hand-brushed half-buried railway tracks curving straight into the turquoise tide!
    rail_l = sk.Path().moveTo(220, 558).cubicTo(480, 474, 720, 424, 1040, 386)
    rail_r = sk.Path().moveTo(320, 560).cubicTo(540, 480, 755, 428, 1055, 388)
    for i in range(18):
        u = i / 17
        q = 1 - u
        x0 = q**2 * 220 + 2 * q * u * 500 + u**2 * 1040
        y0 = q**2 * 558 + 2 * q * u * 470 + u**2 * 386
        x1 = q**2 * 320 + 2 * q * u * 560 + u**2 * 1055
        y1 = q**2 * 560 + 2 * q * u * 476 + u**2 * 388
        a = max(35, 225 - u * 165)
        line(c, x0, y0, x1, y1, max(1.6, 7.5 - u * 5.2), INK, a, pressure=True)
    c.drawPath(rail_l, paint(INK, 232, 3.8, pressure=True))
    c.drawPath(rail_r, paint(INK, 232, 3.8, pressure=True))

    dry_sweep(c, [(60 + j * 55, 434 + sin(j * 0.7) * 4) for j in range(10)], 6, 0x9E9588, 931, a=85)
    spray(c, 938, 445, 370, 260, 40, 34, 2.8, 0x3D3936, 78)

    for bx, by, s, spd, ph in ((740, 152, 0.9, 0.65, 0.0), (795, 138, 0.68, 0.62, 1.4), (920, 176, 0.56, -0.5, 0.7)):
        _seabird(c, bx + local * spd, by + sin(local * 0.04 + ph) * 8, s, local * 0.16 + ph)

    vignette(c, 0x263236, 40)
    fade(c, 1.0 - phase(n, 1680, 1708), 0xF2F5F4)
    fade(c, phase(n, 1838, 1859), PAPER)
