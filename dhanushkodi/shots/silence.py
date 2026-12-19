"""D08 (1500–1679): Sudden hush — translucent teal wash on raw paper & one sinking amber lantern."""
from math import sin
import random

from dhanushkodi.paint import (AMBER, LANTERN, PAPER, TURQ, dot, fade, glow,
                               ink_bank, paint, phase, rice_paper, spray,
                               sweep, vignette)


def draw(c, n: int):
    local = n - 1500
    t = local / 180.0

    # Quiet breathless rice paper tinted softly with granulated turquoise ink washes
    rice_paper(c, 0xEDF2F2, 0x6A9CA6, 108, seed=1)
    ink_bank(c, 640, 430, 1360, 340, 0x245663, 2, a=145)
    ink_bank(c, 640, 260, 1280, 240, 0x4E8E99, 3, a=72)

    # Whisper-soft drifting white sea-foam ribbons across upper silence
    for i in range(4):
        sweep(c, (-40, 48 + i * 28, 380 + sin(local * 0.03 + i) * 40, 36 + i * 28,
                  880, 62 + i * 28, 1320, 44 + i * 28),
              22, PAPER, 145 - i * 20, 810 + i)

    # One glowing warm amber lantern drifting slowly downward into stillness
    lx = 640 + sin(local * 0.04) * 30
    ly = 138 + t * 215
    dim = 1.0 - t * 0.35
    glow(c, lx, ly, 142 * dim, AMBER, 118 * dim)
    glow(c, lx, ly, 46 * dim, LANTERN, 195 * dim)
    dot(c, lx, ly, 8.8, 11.2, 0xFFF5CC, 235 * dim)
    dot(c, lx, ly - 10, 6.2, 2.6, 0x1A1E24, 210 * dim)
    dot(c, lx, ly + 10, 6.2, 2.6, 0x1A1E24, 210 * dim)

    # Delicate sparse rising bubbles & faint teal spatters
    spray(c, 845, 640, 290, 360, 150, 36, 3.0, PAPER, 155)
    rng = random.Random(844)
    for _ in range(20):
        bx = rng.uniform(180, 1100) + sin(local * 0.05 + rng.uniform(0, 6)) * 12
        by = (rng.uniform(40, 520) - local * rng.uniform(0.5, 1.4)) % 520
        r = rng.uniform(1.8, 5.2)
        dot(c, bx, by, r, r, PAPER, rng.uniform(65, 140), w=1.0, pressure=False)

    vignette(c, 0x18343E, 48)
    fade(c, 1.0 - phase(n, 1500, 1530), PAPER)
    fade(c, phase(n, 1656, 1679), 0xF2F5F4)
