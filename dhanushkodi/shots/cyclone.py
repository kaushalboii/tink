"""D06 (1050–1289): Eye of the cyclone — headlight cone, forked lightning & howling storm."""
from math import cos, pi, sin
import random

from xcm.engine import canvas as sk
from dhanushkodi.paint import (AMBER, FOAM, INK, bloom, box, dot,
                               draw_steam_train, dry_sweep, fade, glow,
                               lightning_bolt, line, paint, phase, poly,
                               rain_sheet, sky, vignette, wash)


def draw(c, n: int):
    local = n - 1050
    t = local / 240.0

    # Two sharp cyclone lightning strikes (synced directly to thunder rolls in music.py!)
    fl1 = max(0.0, 1.0 - abs(local - 94) / 7.5)
    fl2 = max(0.0, 1.0 - abs(local - 178) / 6.5)
    flash = max(fl1, fl2 * 0.9)

    # Stormy black-indigo sky brightening explosively during lightning
    sky(
        c,
        0x0C111B if flash < 0.05 else 0x4A6282,
        0x172234 if flash < 0.05 else 0x6D86A8,
        0x223244 if flash < 0.05 else 0x8BA3BA,
        positions=(0.0, 0.55, 1.0),
    )

    # Heavy swirling thunderclouds
    for i, (cx, cy, r, spd) in enumerate((
        (180, 74, 190, 1.2), (490, 56, 220, 1.0), (830, 82, 235, 1.1), (1140, 66, 210, 1.3),
    )):
        bloom(c, (cx - local * spd) % 1540 - 130, cy, r, 0x090D15 if i % 2 else 0x131C2A, 600 + i, a=145, squash=0.6)

    if fl1 > 0.05:
        lightning_bolt(c, 920, 32, 611, fl1)
    if fl2 > 0.05:
        lightning_bolt(c, 360, 26, 612, fl2 * 0.95)

    # Churning black storm ocean rising high behind the flooded rail spit
    box(c, 0, 318, 1280, 222, wash((0, 318), (0, 540), 0x1E2D3B, 0x0D141F, 0x070A0F), 255)
    for k in range(9):
        wy = 330 + k * 24
        p = sk.Path()
        for i in range(52):
            wx = -20 + i * 26
            yy = wy + sin(wx * 0.016 - local * (0.14 + k * 0.012) + k * 1.3) * (6 + k * 1.8)
            p.moveTo(wx, yy) if i == 0 else p.lineTo(wx, yy)
        c.drawPath(p, paint(0xD2E4F0 if k % 2 == 0 else 0x0A0E15, 58 + 38 * flash if k % 2 == 0 else 110, 1.8 + k * 0.16))

    # Flooded low railway spit almost swallowed by surf
    box(c, 0, 412, 1280, 130, 0x0E1219, 240)
    line(c, 0, 414, 1280, 414, 2.8, 0x8BA6B8, 110)

    # Subtle camera shake in the howling gale as Train #653 presses forward
    jx = sin(local * 0.9) * 2.2
    jy = cos(local * 1.3) * 1.8
    train_x = 430 + t * 240 + jx
    draw_steam_train(c, train_x, 412 + jy, 1.18, local, headlight=1.15, wind=0.95, steam_heavy=1.22)

    # Exploding sea-spray plumes slamming against the train undercarriage
    rng = random.Random(633)
    for i in range(28):
        sx = (train_x - 360 + rng.uniform(-60, 560) - local * rng.uniform(1.5, 4.0)) % 1280
        sy = 412 - abs(sin(local * 0.18 + i)) * rng.uniform(12, 48)
        dot(c, sx, sy, rng.uniform(2.5, 6.0), rng.uniform(2.0, 4.5), FOAM, rng.uniform(95, 195))

    # Sweeping horizontal wind-shear spray ribbons
    for i in range(6):
        wy = 150 + i * 54
        off = 1500 - ((local * (15 + i * 2) + i * 260) % 2000)
        pts = [(off + j * 42, wy + sin(j * 0.5 + local * 0.12 + i) * 12) for j in range(13)]
        dry_sweep(c, pts, 18 + (i % 2) * 8, 0xD8E8F4, 650 + i, a=68 + 38 * flash, strands=5)

    # Dense violent diagonal cyclone rain
    rain_sheet(c, local, 240, -0.52, 18, 28, 0xE2EFF8, a_max=115 + 40 * flash, seed=677)

    if flash > 0.08:
        box(c, 0, 0, 1280, 540, 0xEEF6FF, flash * 68)

    vignette(c, 0x05080D, 118)
    fade(c, 1.0 - phase(n, 1050, 1072), 0x0E131D)
    fade(c, phase(n, 1270, 1289), 0x101824)
