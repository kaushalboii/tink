"""K06 (1080–1319): Temple Border — serrated rekku spires morph into a soaring Kanchipuram gopuram."""
from math import sin

from kanchipuram.paint import (CHARCOAL, INK, PAPER, ZARI_DARK, ZARI_GLINT,
                               ZARI_MID, box, draw_gopuram, draw_temple_tooth,
                               fade, glow, gold_dust, ink_bank, line, loaded,
                               paper_margins, phase, rice_paper, spray, sweep,
                               vignette, zari_thread)


def draw(c, n: int):
    local = n - 1080
    t = local / 240.0

    rice_paper(c, PAPER, 0xD2C8B8, 48, seed=606)
    ink_bank(c, 260, 140, 480, 160, 0xB8AEA0, 61, a=52)
    ink_bank(c, 1020, 150, 460, 170, 0xB0A696, 62, a=54)
    paper_margins(c, ink_a=36, gold_a=125)

    base_y = 432

    # Crisp dark woven border rail at bottom spanning edge to edge
    loaded(c, [(48, base_y + 4, 5.2), (640, base_y + 4, 5.8), (1232, base_y + 4, 5.2)], INK, 240, 611, dry=5)
    box(c, 48, base_y + 8, 1184, 34, 0x1A1616, 232)
    line(c, 48, base_y + 18, 1232, base_y + 18, 1.8, ZARI_MID, 230, pressure=False)
    line(c, 48, base_y + 30, 1232, base_y + 30, 1.1, ZARI_GLINT, 195, pressure=False)

    # Repeating serrated temple-border teeth (vairaoosi / rekku) marching outward from center
    tooth_w = 56
    teeth_n = 21
    for i in range(teeth_n):
        cx = 80 + i * tooth_w
        if abs(cx - 640) < 104 or abs(cx - 216) < 48 or abs(cx - 1064) < 48:
            continue
        dist = abs(cx - 640) / 560.0
        rise = phase(local, dist * 46, dist * 46 + 68)
        if rise <= 0.01:
            continue
        h = (64 + 18 * (i % 2)) * rise
        draw_temple_tooth(c, cx, base_y, tooth_w - 6, h, col=INK if i % 2 == 0 else CHARCOAL, gold_outline=True, a=232)

    # Hero monumental Kanchipuram gopuram rising majestically at dead center from the gold border!
    gop_p = phase(local, 36, 178)
    glow(c, 640, 276, 220, ZARI_MID, 68 * gop_p)
    draw_gopuram(c, 640, base_y + 4, scale=1.18, progress=gop_p, ink_col=INK, a=242)

    # Delicate sweeping cloud ink-ribbons & gold horizon filaments framing the tower
    if gop_p > 0.35:
        cp = (gop_p - 0.35) / 0.65
        sweep(c, (120, 228, 280, 210, 410, 244, 520, 232), 18.0, 0x8F8578, int(68 * cp), 621)
        sweep(c, (1160, 210, 990, 226, 860, 192, 762, 206), 18.0, 0x8F8578, int(68 * cp), 622)
        # Radiant golden sun-halo threads looping gently around the kalasam spire
        pts = [
            (640 - 380 * cp + i * (760 * cp / 30), 116 + sin(i * 0.42 + local * 0.04) * 14)
            for i in range(31)
        ]
        zari_thread(c, pts, w=1.6, a=180 * cp, glint=0.85)

    # Distant miniature twin temple silhouettes cleared cleanly from foreground teeth
    side_p = phase(local, 90, 185)
    if side_p > 0.02:
        draw_gopuram(c, 216, base_y + 4, scale=0.48, progress=side_p * 0.96, ink_col=0x3B3530, a=185)
        draw_gopuram(c, 1064, base_y + 4, scale=0.48, progress=side_p * 0.96, ink_col=0x3B3530, a=185)

    # Subtle sumi-e ink spray grounding the towering skyline
    spray(c, 635, 640, 260, 280, 110, 26, 2.5, ZARI_DARK, 95)
    gold_dust(c, 640, 44, cx=640, cy=245, rx=480, ry=160, drift=local * 0.06, a=175)

    vignette(c, 0x2A2218, 38)
    fade(c, 1.0 - phase(n, 1080, 1100), PAPER)
    fade(c, phase(n, 1300, 1319), PAPER)
