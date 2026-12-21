"""K01 (0–179): The Cocoon — a single mulberry twig and silk cocoon unspooling one gold thread."""
from math import cos, pi, sin

from kanchipuram.paint import (CHARCOAL, INK, PAPER, ZARI_DARK, ZARI_GLINT,
                               ZARI_MID, blade, dot, fade, glow, gold_dust,
                               ink_bank, line, loaded, paper_margins, phase,
                               rice_paper, spray, sweep, tamil_font,
                               text_center, vignette, zari_thread, serif_font)


def _mulberry_branch(c, sway: float):
    # Main sumi-e branch entering gracefully from upper-left negative space
    knots = [
        (-24, 96, 8.2),
        (78, 118 + sway * 1.5, 6.8),
        (188, 146 + sway * 3.0, 5.4),
        (312, 162 + sway * 4.5, 4.1),
        (430, 148 + sway * 5.2, 2.8),
        (518, 128 + sway * 6.0, 1.5),
    ]
    loaded(c, knots, INK, 244, 101, dry=6)
    # Upper fork
    fork = [
        (188, 146 + sway * 3.0, 3.6),
        (232, 102 + sway * 3.6, 2.4),
        (286, 74 + sway * 4.2, 1.4),
    ]
    loaded(c, fork, CHARCOAL, 224, 102, dry=3)
    # Expressive tapered mulberry leaves (calligraphic blade strokes)
    leaves = [
        (112, 126 + sway * 2, 126, 84 + sway * 2, 166, 62 + sway * 2, 14.0, 218),
        (154, 140 + sway * 2.5, 134, 186 + sway * 3, 98, 220 + sway * 3, 12.5, 196),
        (264, 156 + sway * 4, 286, 112 + sway * 4, 326, 90 + sway * 4, 13.0, 230),
        (280, 78 + sway * 4, 314, 58 + sway * 4, 344, 62 + sway * 4, 9.5, 195),
        (414, 149 + sway * 5, 444, 116 + sway * 5, 480, 104 + sway * 5, 10.0, 180),
        (372, 155 + sway * 4.8, 362, 196 + sway * 5, 342, 228 + sway * 5, 9.0, 175),
    ]
    for x, y, mx, my, u, v, w, a in leaves:
        blade(c, x, y, mx, my, u, v, w, INK, a)
        # Subtle ink leaf midrib highlight
        line(c, x, y, u, v, 0.9, PAPER, 90, pressure=False)
    spray(c, 105, 340, 138, 120, 42, 26, 2.5, CHARCOAL, 85)


def draw(c, n: int):
    local = n
    t = local / 180.0
    sway = sin(local * 0.04) * 3.5

    # Vast serene warm rice paper — museum handscroll opening
    rice_paper(c, PAPER, 0xD2C8B8, 42, seed=101)
    ink_bank(c, 980, 140, 480, 180, 0xB8AFA0, 11, a=52)
    ink_bank(c, 220, 420, 420, 140, 0xC4BCB0, 12, a=42)
    paper_margins(c, ink_a=38, gold_a=110)

    _mulberry_branch(c, sway)

    # Cocoon suspended delicately from the twig
    cx = 428 + sin(local * 0.032) * 4.5
    cy = 186 + sway * 4.8
    line(c, 426, 149 + sway * 5.1, cx, cy - 26, 1.3, CHARCOAL, 210, pressure=False)

    glow(c, cx, cy, 78, ZARI_MID, 85 + 35 * sin(local * 0.06))
    # Soft off-white silk cocoon painted with crisp oblique nib contour
    dot(c, cx, cy, 17, 25, 0xFCF8EF, 250)
    # Fine silk-wrapped diagonal hatching inside cocoon
    for i in range(-4, 5):
        yy = cy + i * 4.6
        hw = 15.5 * (1.0 - (abs(i) / 5.4) ** 2) ** 0.5
        line(c, cx - hw, yy - 2, cx + hw, yy + 2, 0.9, ZARI_MID if i % 2 == 0 else 0xCFC3B0, 150, pressure=False)
    dot(c, cx, cy, 17, 25, INK, 220, w=2.2, pressure=True)

    # The SINGLE molten zari thread begins unspooling gracefully toward the right scroll edge!
    unspool = phase(local, 28, 170)
    if unspool > 0.01:
        pts = []
        steps = max(2, int(48 * unspool))
        for i in range(steps + 1):
            u = i / 48.0
            px = cx + 8 + u * 780 * unspool + sin(u * 9.0 - local * 0.05) * (16 + 22 * u)
            py = cy + 20 + u * 165 * unspool + sin(u * 6.5 - local * 0.04) * 32 * (0.4 + u * 0.6)
            pts.append((px, py))
        zari_thread(c, pts, w=2.4, a=242, glint=0.82)
        ex, ey = pts[-1]
        glow(c, ex, ey, 32, ZARI_MID, 145)
        dot(c, ex, ey, 3.2, 3.2, ZARI_GLINT, 255)
        # Subtle dry-brush shadow ribbon echoing behind the golden thread
        if len(pts) > 6:
            sweep(c, (
                pts[0][0], pts[0][1] + 22,
                pts[len(pts) // 3][0], pts[len(pts) // 3][1] + 28,
                pts[2 * len(pts) // 3][0], pts[2 * len(pts) // 3][1] + 18,
                ex, ey + 24,
            ), 6.5, CHARCOAL, 52, 108)

    gold_dust(c, 109, 26, cx=720, cy=275, rx=430, ry=155, drift=local * 0.05, a=145)

    # Quiet floating editorial title etched cleanly in open right rice paper
    ta = phase(local, 10, 48) * (1.0 - phase(local, 148, 178))
    if ta > 0.01:
        text_center(c, "காஞ்சிபுரம்", 968, 152, tamil_font(), 24, ZARI_DARK, a=0.92 * ta, bold=True)
        line(c, 884, 178, 1052, 178, 1.2, ZARI_MID, 200 * ta, pressure=False)
        text_center(c, "KANCHIPURAM", 968, 202, serif_font(), 18, INK, a=0.92 * ta, tracking=5.2, bold=True)
        text_center(c, "One Gold Thread", 968, 229, serif_font(), 11.5, CHARCOAL, a=0.72 * ta, tracking=2.4)

    vignette(c, 0x2C2419, 36)
    fade(c, 1.0 - phase(n, 0, 22), PAPER)
    fade(c, phase(n, 162, 179), PAPER)
