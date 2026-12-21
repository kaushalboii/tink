"""K10 (1860–1979): Finale — wide untouched rice paper, one drifting gold thread & artisan seal."""
from math import pi, sin

from kanchipuram.paint import (CHARCOAL, INK, PAPER, ZARI_DARK, ZARI_GLINT,
                               ZARI_MID, dot, draw_lotus, draw_seal_stamp,
                               fade, glow, gold_dust, line, paper_margins,
                               phase, rice_paper, serif_font, tamil_font,
                               text_center, vignette, zari_ribbon, zari_thread)


def draw(c, n: int):
    local = n - 1860
    reveal = phase(local, 6, 62)

    # Serene museum colophon: vast quiet rice paper
    rice_paper(c, PAPER, 0xD2C8B8, 36, seed=1010)
    paper_margins(c, margin_x=42, margin_y=26, ink_a=42, gold_a=135)

    # Single molten zari gold thread breathing softly right across the middle
    line_p = phase(local, 0, 56)
    if line_p > 0.01:
        knots = []
        steps = max(3, int(36 * line_p))
        for i in range(steps + 1):
            u = i / 36.0
            px = 210 + u * 860
            py = 282 + sin(u * pi * 2.0 + local * 0.04) * 9.0
            r = 1.4 + 3.2 * sin(pi * u)
            knots.append((px, py, r))
        zari_ribbon(c, knots, seed=1015, a=238, glint=True)
        zari_thread(c, [(x, y) for x, y, _ in knots], w=1.8, a=215, glint=0.9)

    # Tiny delicate lotus medallion watermark centered softly above title
    draw_lotus(c, 640, 152, scale=0.66, bloom=reveal, angle=sin(local * 0.02) * 2.0, a=205)

    # Crisp centered editorial bilingual title
    if reveal > 0.02:
        glow(c, 640, 240, 180, ZARI_MID, 38 * reveal)
        text_center(c, "காஞ்சிபுரம்", 640, 222, tamil_font(), 36, INK, a=0.94 * reveal, bold=True)
        text_center(c, "KANCHIPURAM", 640, 326, serif_font(), 22, INK, a=0.92 * reveal, tracking=6.5, bold=True)
        text_center(c, "One Gold Thread  ·  Procedural Sumi-e Scroll", 640, 360,
                    serif_font(), 11.5, CHARCOAL, a=0.72 * reveal, tracking=1.8)
        line(c, 530, 386, 750, 386, 0.9, ZARI_DARK, 150 * reveal, pressure=False)
        text_center(c, "Rendered in Python · PySide6 · XCM Ink Engine", 640, 408,
                    serif_font(), 9.8, CHARCOAL, a=0.58 * reveal, tracking=1.2)

    # Authentic vermilion woodblock artisan seal tucked beside the thread end
    seal_p = phase(local, 28, 76)
    if seal_p > 0.02:
        draw_seal_stamp(c, 1094, 282, size=48, char="கா", a=int(238 * seal_p))

    gold_dust(c, 1020, 34, cx=640, cy=270, rx=480, ry=160, drift=local * 0.04, a=150)
    vignette(c, 0x2B2217, 36)
    fade(c, 1.0 - phase(n, 1860, 1882), PAPER)
    fade(c, phase(n, 1954, 1979) * 0.25, PAPER)
