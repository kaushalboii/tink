"""D05 (840–1049): Barometer falls — fierce black ink gale & surgical vermilion semaphore."""
from math import sin

from xcm.engine import canvas as sk
from dhanushkodi.paint import (INK, PAPER, VERMILION, box, dot, dry_sweep, ease,
                               fade, glow, ink_bank, line, loaded, paint,
                               palmyra_palm, phase, place, poly, rain_sheet,
                               rice_paper, spray, sweep, vignette)


def _semaphore(c, x, y, drop_t, local):
    with place(c, x, y, 1.0):
        loaded(c, [(0, 0, 4.8), (0, -125, 4.2), (0, -252, 3.6)], INK, 252, 520, dry=5)
        ang = -32 + drop_t * 32
        with place(c, 0, -210, 1.0, angle=ang):
            box(c, 0, -10, 102, 20, VERMILION, 245)
            c.drawRect(sk.Rect.MakeXYWH(0, -10, 102, 20), paint(INK, 235, 2.2, pressure=True))
            box(c, 70, -10, 10, 20, PAPER, 240)
            dot(c, 0, 0, 9, 9, INK, 252)
        fl = 0.72 + 0.28 * sin(local * 0.25)
        glow(c, -12, -196, 52, VERMILION, 145 * fl)
        dot(c, -12, -196, 6.8, 6.8, 0xFF5A4C, 252 * fl)


def draw(c, n: int):
    local = n - 840
    t = local / 210.0

    # Raw storm-grey rice paper overwhelmed by advancing granulated black cloud banks!
    rice_paper(c, 0xDCDAD4, 0x626A76, 85, seed=5)
    for i, (cx, cy, w, h, spd, col) in enumerate((
        (980, 92, 680, 260, 0.9, 0x1E242E),
        (1180, 130, 740, 290, 1.1, 0x10141C),
        (720, 70, 620, 220, 0.75, 0x2C3440),
        (400, 96, 560, 210, 0.7, 0x424B58),
    )):
        ink_bank(c, cx - local * spd, cy, w, h, col, i + 1, a=145)

    # Choppy swept-ink ocean & flooded railway embankment
    for k in range(5):
        wy = 348 + k * 14
        sweep(c, (-40, wy, 420 - local * 1.4, wy + 8, 860, wy - 6, 1320, wy + 4),
              16 + k * 3, 0x1C222E if k % 2 else 0x3D4654, 130 + k * 16, 530 + k)

    loaded(c, [(-30, 434, 24), (420, 412, 24), (880, 398, 22), (1310, 390, 22)], INK, 248, 538, dry=8)
    box(c, -20, 424, 1320, 125, INK, 250)
    line(c, -20, 420, 1300, 386, 2.8, 0x9CA6B0, 155, pressure=False)

    # Whipping sumi-e palms bending powerfully leftward in the gale
    wind = 0.45 + t * 0.58 + 0.14 * sin(local * 0.18)
    palmyra_palm(c, 165, 424, 198, -0.18, -wind, seed=511)
    palmyra_palm(c, 260, 418, 154, -0.12, -wind * 0.9, seed=512)
    palmyra_palm(c, 1085, 396, 186, -0.22, -wind * 1.05, seed=513)

    _semaphore(c, 845, 400, ease(phase(local, 36, 98)), local)

    # Delicate flying-white wind wisps rushing leftward across ink clouds
    for i in range(4):
        wy = 178 + i * 58
        off = 1480 - ((local * (12 + i * 2) + i * 290) % 1920)
        pts = [(off + j * 44, wy + sin(j * 0.6 + local * 0.09 + i) * 10) for j in range(12)]
        dry_sweep(c, pts, 6.5, 0x202630 if i % 2 else PAPER, 540 + i, a=64)

    spray(c, 555, 640, 300, 560, 170, 58, 3.0, INK, 90)
    rain_sheet(c, local, int(85 + t * 145), -0.45, 14, 24, 0x161B24, a_max=110, seed=560)

    vignette(c, 0x11151E, 72)
    fade(c, 1.0 - phase(n, 840, 864), 0xE2DFDA)
    fade(c, phase(n, 1028, 1049), 0x1B212C)
