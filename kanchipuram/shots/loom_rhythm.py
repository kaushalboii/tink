"""K08 (1530–1709): The Loom's Rhythm — kinetic bamboo harnesses, suspended gold bobbins & swaying warp."""
from math import cos, pi, sin

from kanchipuram.paint import (CHARCOAL, INK, PAPER, ZARI_DARK, ZARI_GLINT,
                               ZARI_MID, box, dot, fade, glow, gold_dust,
                               line, loaded, paper_margins, phase, poly,
                               rice_paper, spray, sweep, vignette, zari_thread)


def _bobbin_pendulum(c, x, anchor_y, length, angle, col=INK, gold=False):
    bx = x + sin(angle) * length
    by = anchor_y + cos(angle) * length
    if gold:
        zari_thread(c, [(x, anchor_y), (bx, by)], w=2.0, a=235, glint=0.85)
    else:
        line(c, x, anchor_y, bx, by, 1.4, CHARCOAL, 185, pressure=False)
    # Teardrop wooden Kanchipuram pirn weight
    poly(c, [(bx - 7, by - 4), (bx + 7, by - 4), (bx + 10, by + 20), (bx, by + 30), (bx - 10, by + 20)],
         col, 240, w=2.0, edge=INK)
    if gold:
        glow(c, bx, by + 12, 26, ZARI_MID, 105)
        line(c, bx - 6, by + 8, bx + 6, by + 8, 2.0, ZARI_GLINT, 240, pressure=False)
        line(c, bx - 7, by + 15, bx + 7, by + 15, 2.0, ZARI_MID, 235, pressure=False)
    else:
        line(c, bx - 6, by + 12, bx + 6, by + 12, 1.2, ZARI_MID, 165, pressure=False)


def draw(c, n: int):
    local = n - 1530
    beat = sin(local * 0.14)
    beat2 = cos(local * 0.14)

    rice_paper(c, PAPER, 0xD1C7B8, 46, seed=808)
    paper_margins(c, ink_a=38, gold_a=125)

    # Top & middle heddle harness shafts rising and falling in rhythmic counterpoint
    y_top_bar = 112 + beat * 28
    y_mid_bar = 198 - beat * 28
    loaded(c, [(92, y_top_bar, 6.2), (640, y_top_bar, 6.8), (1188, y_top_bar, 6.2)], INK, 242, 811, dry=5)
    loaded(c, [(132, y_mid_bar, 5.4), (640, y_mid_bar, 5.8), (1148, y_mid_bar, 5.4)], CHARCOAL, 224, 812, dry=5)
    line(c, 92, y_top_bar - 6, 1188, y_top_bar - 6, 1.8, ZARI_MID, 210, pressure=False)
    line(c, 132, y_mid_bar + 6, 1148, y_mid_bar + 6, 1.6, ZARI_DARK, 195, pressure=False)

    # Crossed taut warp threads forming a dynamic kinetic optical weave!
    for i in range(44):
        u = i / 43.0
        x = 160 + u * 960
        is_gold = (i % 7 == 0)
        y_end = y_top_bar if i % 2 == 0 else y_mid_bar
        line(c, x, 0, x, y_end, 1.3 if is_gold else 0.85,
             ZARI_MID if is_gold else INK, 215 if is_gold else 96, pressure=False)
        # Below the shaft converging gently toward the cloth fell line
        line(c, x, y_end, x + (i % 2 * 2 - 1) * 14 * beat, 540,
             1.5 if is_gold else 0.9, ZARI_MID if is_gold else CHARCOAL, 200 if is_gold else 82, pressure=False)

    # Seven poised suspended bobbins swinging like musical metronomes
    for k in range(7):
        bx = 240 + k * 133
        gold = (k == 3 or k == 1 or k == 5)
        ang = sin(local * 0.11 + k * 0.65) * (0.20 if gold else 0.14)
        length = 186 + (k % 2) * 58 + beat * (18 if k % 2 == 0 else -18)
        _bobbin_pendulum(c, bx, y_top_bar if k % 2 == 0 else y_mid_bar, length, ang,
                         col=ZARI_DARK if gold else 0x201C1B, gold=gold)

    # Resonant horizontal soundwave ripples of molten gold pulsing off the central beat!
    pulse = max(0.0, abs(beat2) ** 2)
    wave_pts = [
        (80 + i * (1120 / 40), 392 + sin(i * 0.65 - local * 0.22) * (12 + 26 * pulse))
        for i in range(41)
    ]
    zari_thread(c, wave_pts, w=2.4, a=225, glint=0.92)
    glow(c, 640, 392, 160 + 80 * pulse, ZARI_MID, 46 * pulse)

    # Expressive dry-brush beat arcs flanking the looms
    sweep(c, (88, 360, 150, 290, 210, 440, 280, 380), 8.0, CHARCOAL, 85, 821)
    sweep(c, (1192, 360, 1130, 430, 1070, 280, 1000, 340), 8.0, CHARCOAL, 85, 822)
    spray(c, 825, 640, 392, 320, 42, 26, 2.2, ZARI_DARK, 95)
    gold_dust(c, 830, 40, cx=640, cy=280, rx=520, ry=190, drift=local * 0.1, a=175)

    vignette(c, 0x2A2218, 36)
    fade(c, 1.0 - phase(n, 1530, 1548), PAPER)
    fade(c, phase(n, 1690, 1709), PAPER)
