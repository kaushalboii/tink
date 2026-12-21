"""K03 (390–599): Warping the Silk — hundreds of vertical ink warp threads drawn taut across paper."""
from math import sin
import random

from kanchipuram.paint import (CHARCOAL, INK, PAPER, ZARI_DARK, ZARI_GLINT,
                               ZARI_MID, box, dot, fade, glow, gold_dust,
                               line, loaded, paper_margins, phase, rice_paper,
                               spray, sweep, vignette, zari_thread)


def draw(c, n: int):
    local = n - 390
    t = local / 210.0

    rice_paper(c, PAPER, 0xCFC6B8, 44, seed=303)
    paper_margins(c, ink_a=36, gold_a=120)

    # Wide wooden top & bottom loom beams painted with oblique brush edges
    loaded(c, [(96, 56, 7.2), (440, 56, 8.0), (840, 56, 7.6), (1184, 56, 7.2)], INK, 238, 311, dry=6)
    loaded(c, [(96, 484, 7.2), (440, 484, 7.8), (840, 484, 7.4), (1184, 484, 7.2)], INK, 238, 312, dry=6)

    # Hundreds of fine silk warp filaments dropping down sequentially like ink rain
    rng = random.Random(305)
    warp_left, warp_right = 152, 1128
    count = 96
    for i in range(count):
        u = i / (count - 1)
        x = warp_left + u * (warp_right - warp_left)
        # Drop progress staggered from center outward in a serene symmetrical wave
        dist_center = abs(u - 0.5) * 2.0
        drop = phase(local, dist_center * 56, dist_center * 56 + 68)
        if drop <= 0.01:
            continue
        y1 = 62 + (416 * drop)
        is_selvedge = i < 7 or i >= count - 7
        is_accent = i % 16 == 0
        vib = sin(local * 0.22 + i * 0.7) * (1.8 * (1.0 - drop * 0.75))
        if is_selvedge or is_accent:
            col = ZARI_MID if is_selvedge else ZARI_DARK
            line(c, x, 62, x + vib, y1, 1.8 if is_selvedge else 1.2, col, 225 if is_selvedge else 175, pressure=False)
            if is_selvedge and i in (3, count - 4):
                line(c, x, 62, x + vib, y1, 0.9, ZARI_GLINT, 210, pressure=False)
        else:
            shade = INK if i % 3 == 0 else CHARCOAL
            a = rng.uniform(82, 178)
            line(c, x, 62, x + vib, y1, rng.uniform(0.65, 1.25), shade, a, pressure=False)

    # Slowly descending carved bamboo reed comb (achchu) tensioning the warp
    comb_p = phase(local, 42, 178)
    comb_y = 92 + comb_p * 265 + sin(local * 0.14) * 3.0
    if comb_p > 0.01:
        glow(c, 640, comb_y, 340, ZARI_MID, 26)
        box(c, 128, comb_y - 11, 1024, 22, 0x1A1514, 232)
        line(c, 128, comb_y - 11, 1152, comb_y - 11, 1.8, ZARI_MID, 215, pressure=False)
        line(c, 128, comb_y + 11, 1152, comb_y + 11, 1.6, ZARI_DARK, 220, pressure=False)
        # Tiny vertical brass reed teeth gleaming inside the wooden frame
        for tx in range(148, 1136, 12):
            line(c, tx, comb_y - 9, tx, comb_y + 9, 1.0, ZARI_GLINT if tx % 36 == 0 else 0x8F8372, 170, pressure=False)

    # One glowing horizontal zari tension guide gliding in the bottom half
    guide_p = phase(local, 100, 195)
    if guide_p > 0.02:
        pts = [
            (warp_left + (warp_right - warp_left) * (i / 24) * guide_p,
             396 + sin(i * 0.8 + local * 0.08) * 3.5 * (1 - guide_p * 0.7))
            for i in range(25)
        ]
        zari_thread(c, pts, w=2.5, a=240, glint=0.9)
        dot(c, pts[-1][0], pts[-1][1], 3.4, 3.4, ZARI_GLINT, 255)

    # Subtle drifting ink dust wisps beside the selvedges
    sweep(c, (40, 260, 88, 220, 112, 310, 136, 265), 14.0, 0x7A736A, 64, 330)
    sweep(c, (1240, 240, 1196, 286, 1172, 198, 1144, 248), 14.0, 0x7A736A, 64, 331)
    spray(c, 340, 640, comb_y, 380, 18, 28, 2.0, ZARI_DARK, 95)
    gold_dust(c, 342, 30, cx=640, cy=270, rx=490, ry=185, drift=local * 0.06, a=155)

    vignette(c, 0x2C2419, 34)
    fade(c, 1.0 - phase(n, 390, 410), PAPER)
    fade(c, phase(n, 580, 599), PAPER)
