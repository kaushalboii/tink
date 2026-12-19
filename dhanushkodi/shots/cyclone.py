"""D06 (1050–1289): Eye of the cyclone — violent sumi-e ink storm, forked lightning & amber cone."""
from math import cos, sin
import random

from dhanushkodi.paint import (AMBER, FOAM, INK, PAPER, box, dot,
                               draw_steam_train, dry_sweep, fade, ink_bank,
                               lightning_bolt, line, paint, phase, rain_sheet,
                               rice_paper, spray, sweep, vignette)


def draw(c, n: int):
    local = n - 1050
    t = local / 240.0

    fl1 = max(0.0, 1.0 - abs(local - 94) / 7.5)
    fl2 = max(0.0, 1.0 - abs(local - 178) / 6.5)
    flash = max(fl1, fl2 * 0.9)

    # Storm-inked rice paper flaring brilliantly white during lightning strikes
    rice_paper(c, 0x262E3A if flash < 0.05 else 0x8A9DB4, 0x0C1018, 175, seed=2)
    for i, (cx, cy, w, h, spd) in enumerate((
        (220, 92, 680, 260, 1.2), (660, 68, 720, 290, 1.0), (1120, 96, 680, 270, 1.3),
    )):
        ink_bank(c, (cx - local * spd) % 1540 - 130, cy, w, h, 0x090C12, i + 1, a=185)

    if fl1 > 0.05:
        lightning_bolt(c, 920, 28, 611, fl1)
    if fl2 > 0.05:
        lightning_bolt(c, 360, 22, 612, fl2 * 0.95)

    # Swirling furious black sumi-e ocean crests
    for k in range(7):
        wy = 330 + k * 24
        sweep(c, (-40, wy, 360 - local * 2.2, wy + 10, 820, wy - 10, 1320, wy + 6),
              18 + k * 3.5, 0x0A0E14 if k % 2 else 0x3D4C5C, 175 if k % 2 else 110, 620 + k)
    box(c, 0, 412, 1280, 130, INK, 248)
    line(c, 0, 414, 1280, 414, 2.4, 0x9FB2C0, 135, pressure=False)

    # Train #653 pressing blindly through the storm with raw flying-white smoke!
    jx, jy = sin(local * 0.9) * 2.2, cos(local * 1.3) * 1.8
    train_x = 430 + t * 240 + jx
    draw_steam_train(c, train_x, 412 + jy, 1.18, local, headlight=1.18, wind=1.0, steam_heavy=1.28)

    # Explosive white sea-spray spatters smashing the rail spit
    spray(c, 634 + (local // 2) % 3, train_x + 40, 408, 320, 32, 68, 4.4, FOAM, 175)
    for i in range(5):
        wy = 148 + i * 58
        off = 1500 - ((local * (15 + i * 2) + i * 260) % 2000)
        pts = [(off + j * 42, wy + sin(j * 0.5 + local * 0.12 + i) * 10) for j in range(13)]
        dry_sweep(c, pts, 6.5, FOAM, 650 + i, a=54 + 28 * flash)

    rain_sheet(c, local, 245, -0.52, 18, 28, 0xE6EFF6, a_max=115 + 45 * flash, seed=677)
    if flash > 0.08:
        box(c, 0, 0, 1280, 540, 0xF5F8FC, flash * 74)

    vignette(c, 0x05080D, 108)
    fade(c, 1.0 - phase(n, 1050, 1072), 0x1B212C)
    fade(c, phase(n, 1270, 1289), 0xE8E6E1)
