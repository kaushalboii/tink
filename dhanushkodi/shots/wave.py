"""D07 (1290–1499): Iconic sumi-e great wave tearing across bare rice paper above Train #653."""
from math import cos, pi, sin
import random

from xcm.engine import canvas as sk
from dhanushkodi.paint import (FOAM, INK, PAPER, blade, box, dot,
                               draw_steam_train, drag, dry_sweep, ease, fade,
                               ink_bank, line, loaded, paint, phase, rain_sheet,
                               rice_paper, spray, sweep, vignette)


def _sumi_great_wave(c, rise: float, local: int):
    crest_x = 890 - rise * 265
    crest_y = 335 - rise * 268

    # Bold black-ink curling wave body exploding right off bare white rice paper!
    wave = (
        sk.Path()
        .moveTo(1320, 560).lineTo(1320, 118)
        .cubicTo(1160, 46 - rise * 30, 960, 16 + (1 - rise) * 180, crest_x - 32, crest_y)
        .cubicTo(crest_x - 118, crest_y + 22, crest_x - 126, crest_y + 98, crest_x - 52, crest_y + 130)
        .cubicTo(crest_x + 30, crest_y + 152, 860 - rise * 140, 290, 740 - rise * 120, 392)
        .cubicTo(540, 420, 280, 425, -40, 438)
        .lineTo(-40, 560).close()
    )
    c.drawPath(wave, paint(0x162430, 245))
    # Heavy raw oblique-nib calligraphic outline wrapping the towering crest
    c.drawPath(wave, paint(INK, 255, 8.5, pressure=True))

    # Sweeping inner flying-white dry-brush streaks giving the wave violent velocity!
    for s in range(7):
        off = s * 22
        sweep(
            c,
            (1310, 196 + off * 1.4,
             1110, 120 + off,
             940 - rise * 80, 78 + off + (1 - rise) * 155,
             crest_x - 10 + off * 0.4, crest_y + 42 + off * 0.9),
            8.5 - s * 0.5,
            PAPER if s % 2 == 0 else 0x8AA6B6,
            195 - s * 18,
            710 + s,
        )

    # Clawing Hokusai ink-and-paper foam tongues ripping forward from the apex!
    rng = random.Random(711)
    for i in range(16):
        ang = (i / 15) * pi * 1.1 + 0.25
        bx = crest_x + cos(ang) * 42 * (0.55 + 0.45 * rise)
        by = crest_y + 34 - sin(ang) * 38 * (0.55 + 0.45 * rise)
        reach = rng.uniform(44, 88) * (0.5 + 0.5 * rise)
        tx = bx - cos(ang - 0.55) * reach - 28
        ty = by + sin(ang - 0.55) * reach * 0.45 + 18
        blade(c, bx, by, (bx + tx) * 0.5 - 12, (by + ty) * 0.5 - 18, tx, ty,
              rng.uniform(7.5, 13.5), PAPER if i % 2 == 0 else FOAM, 235)
        blade(c, bx, by, (bx + tx) * 0.5 - 12, (by + ty) * 0.5 - 18, tx, ty,
              2.6, INK, 165)

    # Dramatic ink & white foam spatters radiating outward from the breaking crest!
    spray(c, 720, crest_x - 68, crest_y + 24, 130, 62, 72, 4.6, INK, 165)
    spray(c, 721, crest_x - 84, crest_y + 32, 145, 74, 68, 5.0, PAPER, 220)


def draw(c, n: int):
    local = n - 1290
    t = local / 210.0

    # High-contrast raw rice paper so the colossal black ink wave hits like a woodblock print!
    rice_paper(c, 0xF3F0EA, 0x9CA4AC, 72, seed=4)
    ink_bank(c, 210, 120, 620, 220, 0x4E5866, 3, a=76)
    ink_bank(c, 680, 74, 640, 180, 0x7A828C, 2, a=56)

    train_x = 340 + sin(local * 0.05) * 14
    draw_steam_train(c, train_x, 428, 0.94, local, headlight=1.1, wind=1.0, steam_heavy=1.08)

    rise = ease(min(1.0, t / 0.72))
    _sumi_great_wave(c, rise, local)

    rain_sheet(c, local, 160, -0.5, 16, 26, 0x1A222E, a_max=82, seed=744)

    # Final sweeping white-ink curtain swallowing the screen into hush (D08)
    crash = phase(local, 148, 209)
    if crash > 0.01:
        for i in range(6):
            sweep(c, (1320, 60 + i * 86, 860, 48 + i * 86, 420, 74 + i * 86, -40, 62 + i * 86),
                  95, PAPER, int(215 * crash), 760 + i)
        fade(c, crash, PAPER)

    vignette(c, 0x1A2028, 52 * (1.0 - crash * 0.7))
    fade(c, 1.0 - phase(n, 1290, 1306), 0xE8E6E1)
