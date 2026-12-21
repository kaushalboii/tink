"""K09 (1710–1859): Unfurling in the Wind — the finished Kanchipuram saree lifts across bare paper."""
from math import cos, pi, sin

from kanchipuram.paint import (CHARCOAL, INK, PAPER, ZARI_DARK, ZARI_GLINT,
                               ZARI_MID, dot, draw_lotus, draw_temple_tooth,
                               fade, glow, gold_dust, ink_bank, line,
                               paper_margins, phase, poly, rice_paper, spray,
                               sweep, vignette, zari_thread)


def _cloth_y(u: float, local: float) -> float:
    return 276 - sin(u * pi * 2.1 - local * 0.065) * 92 + (u - 0.5) * -36


def draw(c, n: int):
    local = n - 1710
    prog = phase(local, 0, 75)

    rice_paper(c, PAPER, 0xCFC5B4, 46, seed=909)
    ink_bank(c, 420, 180, 560, 175, 0xC4B9AA, 91, a=46)
    ink_bank(c, 920, 380, 520, 165, 0xB8AE9E, 92, a=44)
    paper_margins(c, ink_a=38, gold_a=125)

    segs = 44
    half_h = 84
    top_edge, bot_edge, mid_line = [], [], []
    for i in range(segs + 1):
        u = (i / segs) * (0.28 + 0.72 * prog)
        x = -40 + u * 1360
        cy = _cloth_y(u, local)
        h_wave = half_h * (0.76 + 0.24 * cos(u * pi * 2.2 - local * 0.065))
        top_edge.append((x, cy - h_wave))
        bot_edge.append((x, cy + h_wave))
        mid_line.append((x, cy))

    # Grounding ink shadow drift flowing gently under the billowing silk cloth
    shadow_pts = [(x, y + 66) for x, y in bot_edge[::2]]
    if len(shadow_pts) >= 4:
        sweep(c, (
            shadow_pts[0][0], shadow_pts[0][1],
            shadow_pts[len(shadow_pts) // 3][0], shadow_pts[len(shadow_pts) // 3][1] + 12,
            shadow_pts[2 * len(shadow_pts) // 3][0], shadow_pts[2 * len(shadow_pts) // 3][1] - 12,
            shadow_pts[-1][0], shadow_pts[-1][1],
        ), 30.0, 0x5A544C, 68, 915)

    # Billowing charcoal silk saree body polygon
    saree_poly = top_edge + bot_edge[::-1]
    poly(c, saree_poly, 0x1A1617, 236, w=2.8, edge=INK)

    # Fine flowing weft striations echoing the wind curve
    for frac in (-0.68, -0.45, -0.22, 0.0, 0.22, 0.45, 0.68):
        col = ZARI_MID if abs(frac) > 0.55 else (ZARI_DARK if frac == 0 else 0x4E463B)
        pts = [
            (top_edge[i][0], top_edge[i][1] + (bot_edge[i][1] - top_edge[i][1]) * (0.5 + frac * 0.5))
            for i in range(len(top_edge))
        ]
        line_w = 2.1 if abs(frac) > 0.55 else (1.4 if frac == 0 else 1.0)
        if abs(frac) > 0.55:
            zari_thread(c, pts, w=line_w, a=232, glint=0.88)
        else:
            for a, b in zip(pts, pts[1:]):
                line(c, a[0], a[1], b[0], b[1], line_w, col, 165 if frac == 0 else 118, pressure=False)

    # Radiant molten gold zari border ribbons edging top & bottom of the flowing saree!
    zari_thread(c, top_edge, w=4.2, a=246, glint=0.95)
    zari_thread(c, bot_edge, w=4.2, a=246, glint=0.95)

    # Tiny serrated temple border teeth gliding along the bottom zari edge
    for i in range(2, len(bot_edge) - 2, 2):
        bx, by = bot_edge[i]
        draw_temple_tooth(c, bx, by, 22, 24, col=ZARI_DARK, gold_outline=True, a=230)

    # Three golden lotus medallions riding gracefully across the silk body
    for idx in (len(mid_line) // 4, len(mid_line) // 2, 3 * len(mid_line) // 4):
        if 0 < idx < len(mid_line):
            lx, ly = mid_line[idx]
            ang = sin(local * 0.04 + idx) * 8.0
            glow(c, lx, ly, 46, ZARI_MID, 68)
            draw_lotus(c, lx, ly, scale=0.58, bloom=min(1.0, prog * 1.1), angle=ang, a=238)

    # Long shimmering zari warp fringe trailing into empty rice paper
    tx, ty = mid_line[-1]
    for k in range(-5, 6):
        fy0 = ty + k * 14
        fringe = [
            (tx, fy0),
            (tx + 44, fy0 + sin(local * 0.14 + k) * 9),
            (tx + 88, fy0 + sin(local * 0.14 + k + 1.2) * 16),
        ]
        zari_thread(c, fringe, w=1.4, a=215 - abs(k) * 18, glint=0.75)

    # Expressive wind brush sweeps & floating gold flecks
    spray(c, 920, 640, 270, 480, 140, 32, 2.5, ZARI_DARK, 110)
    gold_dust(c, 925, 52, cx=640, cy=270, rx=560, ry=190, drift=local * 0.11, a=190)

    vignette(c, 0x292116, 36)
    fade(c, 1.0 - phase(n, 1710, 1728), PAPER)
    fade(c, phase(n, 1842, 1859), PAPER)
