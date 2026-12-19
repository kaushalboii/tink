"""D08 (1500–1679): Sudden hush — translucent turquoise stillness & one sinking lantern."""
from math import cos, pi, sin
import random

from xcm.engine import canvas as sk
from dhanushkodi.paint import (AMBER, FOAM, LANTERN, TURQ, bloom, box, dot, fade,
                               glow, line, mist_band, paint, phase, sky, vignette,
                               wash)


def draw(c, n: int):
    local = n - 1500
    t = local / 180.0

    # Dissolve from pale storm sea-foam into tranquil deep translucent ocean-teal
    sky(c, 0xC8DDE2, 0x5B93A1, 0x265463, 0x0F2630, positions=(0.0, 0.28, 0.68, 1.0))

    # Gentle fading sunbeams piercing down through calm settling water
    for i in range(7):
        bx = 180 + i * 165 + sin(local * 0.02 + i) * 20
        beam = wash((bx, 0), (bx + 90, 520), (0xEBF6F7, 68 * (1 - t * 0.35)), (0x7CC0CC, 22), (0x0F2630, 0))
        c.drawPath(sk.Path().addPoly([(bx - 28, -10), (bx + 28, -10), (bx + 150, 550), (bx + 30, 550)], True), paint(beam, 255))

    # Drifting silent white sea-foam wisps settling peacefully across the top
    for i in range(5):
        mist_band(c, 220 + i * 240 + sin(local * 0.025 + i) * 40, 48 + i * 24, 380, 26, FOAM, 810 + i, a=68 * (1 - t * 0.45))

    # Single small warm railway lantern drifting silently downward through the blue hush
    lx = 640 + sin(local * 0.04) * 34
    ly = 138 + t * 215
    dim = 1.0 - t * 0.42
    glow(c, lx, ly, 128 * dim, AMBER, 108 * dim)
    glow(c, lx, ly, 44 * dim, LANTERN, 175 * dim)
    dot(c, lx, ly, 8.5, 11.0, 0xFFF3C6, 220 * dim)
    dot(c, lx, ly - 10, 6.0, 2.5, 0x1D2228, 185 * dim)
    dot(c, lx, ly + 10, 6.0, 2.5, 0x1D2228, 185 * dim)

    # Slow delicate bubbles ascending quietly into light
    rng = random.Random(844)
    for _ in range(28):
        bx = rng.uniform(180, 1100) + sin(local * 0.05 + rng.uniform(0, 6)) * 12
        by = (rng.uniform(40, 520) - local * rng.uniform(0.5, 1.4)) % 520
        r = rng.uniform(1.6, 5.2)
        dot(c, bx, by, r, r, 0xE6F6F8, rng.uniform(45, 120), w=1.0)

    vignette(c, 0x0A1C24, 72)
    fade(c, 1.0 - phase(n, 1500, 1532), 0xE7EFF2)
    fade(c, phase(n, 1656, 1679), 0xE7F0F0)
