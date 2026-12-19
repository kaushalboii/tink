"""D05 (840–1049): The barometer drops — red semaphore arm falls & palms whip in the gale."""
from math import cos, pi, sin
import random

from xcm.engine import canvas as sk
from dhanushkodi.paint import (AMBER, CRIMSON, INK, LANTERN, bloom, box, dot,
                               dry_sweep, ease, fade, glow, key, line, mist_band,
                               paint, palmyra_palm, phase, place, poly,
                               rain_sheet, sky, vignette, wash)


def _semaphore(c, x, y, drop_t, local):
    """Iconic Indian Railways semaphore signal pole dropping into danger position."""
    with place(c, x, y, 1.0):
        # Tall iron lattice mast
        line(c, 0, 0, 0, -250, 6.2, 0x111319, 250)
        box(c, -8, -254, 16, 12, 0x111319, 250)
        # Pivot arm rotating from safe (angled down) to stop/horizontal danger
        ang = -32 + drop_t * 32
        with place(c, 0, -210, 1.0, angle=ang):
            box(c, 0, -9, 98, 18, CRIMSON, 240)
            box(c, 68, -9, 10, 18, 0xF5EEDD, 225)
            dot(c, 0, 0, 9, 9, 0x101218, 250)
        # Glowing red signal lantern
        fl = 0.72 + 0.28 * sin(local * 0.25)
        glow(c, -12, -196, 48, 0xFF3E30, 125 * fl)
        dot(c, -12, -196, 6.5, 6.5, 0xFF6B5C, 250 * fl)


def draw(c, n: int):
    local = n - 840
    t = local / 210.0

    # Sky violently darkening from bruised plum-amber into heavy cyclone charcoal
    sky(c, 0x1C2332, 0x2C354A, 0x4A4352, 0x6E4948, 0x18202B, positions=(0.0, 0.35, 0.62, 0.76, 1.0))

    # Colossal advancing cyclone cloud shelf rolling in from the right
    for i, (cx, cy, r, spd) in enumerate((
        (980, 96, 220, 0.9),
        (1180, 128, 250, 1.1),
        (760, 74, 195, 0.75),
        (460, 92, 180, 0.7),
        (180, 118, 175, 0.65),
    )):
        bloom(c, cx - local * spd, cy, r, 0x0E131D if i % 2 else 0x182030, 500 + i, a=135, squash=0.58)

    # Choppy rising dark sea swelling behind the sandy berm
    box(c, 0, 344, 1280, 196, wash((0, 344), (0, 540), 0x2A3646, 0x141C28, 0x0A0E14), 255)
    for k in range(8):
        wy = 352 + k * 24
        p = sk.Path()
        for i in range(48):
            wx = -20 + i * 28
            yy = wy + sin(wx * 0.014 - local * (0.09 + k * 0.01) + k) * (4 + k * 1.4)
            p.moveTo(wx, yy) if i == 0 else p.lineTo(wx, yy)
        c.drawPath(p, paint(0xA4BCCE if k % 2 == 0 else 0x0B1018, 52 + k * 8, 1.5))

    # Exposed curved railway embankment & wet steel rails receding into storm mist
    poly(c, [(-20, 560), (-20, 424), (360, 408), (780, 396), (1300, 388), (1300, 560)], 0x121419, 250)
    # Wet glinting railway ties & rails
    line(c, -20, 426, 1300, 390, 3.0, 0x687484, 145)
    line(c, -20, 438, 1300, 398, 2.6, 0x4A5464, 125)

    # Gale-whipped coastal palmyra palms bending dramatically leftward
    wind = 0.42 + t * 0.55 + 0.14 * sin(local * 0.18)
    palmyra_palm(c, 165, 426, 195, -0.18, -wind, seed=511)
    palmyra_palm(c, 260, 420, 152, -0.12, -wind * 0.9, seed=512)
    palmyra_palm(c, 1085, 396, 184, -0.22, -wind * 1.05, seed=513)

    # Iconic Indian Railways semaphore signal dropping into stop warning!
    drop = ease(phase(local, 36, 98))
    _semaphore(c, 845, 402, drop, local)

    # Sweeping horizontal dry-brush wind & salt-spray ribbons whipping across frame
    for i in range(5):
        wy = 190 + i * 56
        off = 1480 - ((local * (11 + i * 2) + i * 290) % 1920)
        pts = [(off + j * 44, wy + sin(j * 0.6 + local * 0.09 + i) * 10) for j in range(12)]
        dry_sweep(c, pts, 14 + (i % 2) * 8, 0xC8D8E4, 540 + i, a=62, strands=4)

    # Heavy slanting cyclone rain building rapidly
    rain_sheet(c, local, int(75 + t * 145), -0.45, 14, 24, 0xDCEAF6, a_max=92, seed=560)

    vignette(c, 0x070A10, 108)
    fade(c, 1.0 - phase(n, 840, 864), 0x1A2230)
    fade(c, phase(n, 1028, 1049), 0x0E131D)
