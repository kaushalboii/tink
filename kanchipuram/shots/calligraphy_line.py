"""K02 (180–389): The Calligraphy Line — the gold thread becomes a soaring sumi-e brushstroke."""
from math import cos, pi, sin

from kanchipuram.paint import (CHARCOAL, INK, PAPER, ZARI_DARK, ZARI_GLINT,
                               ZARI_MID, dot, fade, glow, gold_dust, ink_bank,
                               paper_margins, phase, rice_paper, spray, sweep,
                               vignette, zari_ribbon, zari_thread)


def _ribbon_point(u: float, local: float):
    x = -40 + u * 1360
    y = (
        286
        - sin(u * pi * 2.15 - local * 0.018) * 124
        + sin(u * pi * 4.4 + local * 0.012) * 28
        - (u - 0.5) * 44
    )
    return x, y


def draw(c, n: int):
    local = n - 180
    prog = phase(local, 0, 175)

    rice_paper(c, PAPER, 0xCEC5B6, 46, seed=202)
    ink_bank(c, 340, 170, 520, 180, 0xC2B8AA, 21, a=44)
    ink_bank(c, 960, 390, 540, 180, 0xB8AEA0, 22, a=48)
    paper_margins(c, ink_a=38, gold_a=115)

    # Bold sweeping charcoal ink calligraphy ribbon beneath — the shadow of the silk
    steps = max(4, int(52 * prog))
    char_pts = []
    for i in range(steps + 1):
        u = i / 52.0
        px, py = _ribbon_point(u, local)
        char_pts.append((px, py + 34 + sin(u * 6.0) * 12, 3.0 + 18.0 * sin(pi * u) ** 0.7))
    if len(char_pts) >= 4:
        sweep(c, (
            char_pts[0][0], char_pts[0][1],
            char_pts[len(char_pts) // 3][0], char_pts[len(char_pts) // 3][1] - 28,
            char_pts[2 * len(char_pts) // 3][0], char_pts[2 * len(char_pts) // 3][1] + 24,
            char_pts[-1][0], char_pts[-1][1],
        ), 24.0, CHARCOAL, 165, 204)

    # Secondary wispy flying-white ink stroke echoing above
    if prog > 0.2:
        p2 = min(1.0, (prog - 0.15) / 0.85)
        k2 = []
        n2 = max(4, int(36 * p2))
        for i in range(n2 + 1):
            u = i / 36.0
            px, py = _ribbon_point(u, local + 18)
            k2.append((px + 12, py - 42 - sin(u * 5.0) * 10, 1.5 + 7.5 * sin(pi * u)))
        sweep(c, (
            k2[0][0], k2[0][1],
            k2[len(k2) // 3][0], k2[len(k2) // 3][1] + 18,
            k2[2 * len(k2) // 3][0], k2[2 * len(k2) // 3][1] - 18,
            k2[-1][0], k2[-1][1],
        ), 10.5, INK, 118, 206)

    # Hero molten ZARI GOLD calligraphy ribbon
    zari_knots = []
    for i in range(steps + 1):
        u = i / 52.0
        px, py = _ribbon_point(u, local)
        r = 2.4 + 12.0 * (sin(pi * u) ** 0.72) * (0.72 + 0.28 * cos(u * 12.0))
        zari_knots.append((px, py, r))
    if len(zari_knots) >= 3:
        zari_ribbon(c, zari_knots, seed=210, a=242, glint=True)
        # Fine luminous companion filament curling lazily around the hero ribbon
        hair = [
            (px, py + sin(i * 0.45 - local * 0.08) * (16 + r * 0.9))
            for i, (px, py, r) in enumerate(zari_knots)
        ]
        zari_thread(c, hair, w=1.6, a=225, glint=0.9)
        hx, hy, _ = zari_knots[-1]
        glow(c, hx, hy, 56, ZARI_MID, 145)
        dot(c, hx, hy, 4.0, 4.0, ZARI_GLINT, 255)

    # Organic ink and gold spatters flying along the brush trajectory
    spray(c, 221, 360, 290, 140, 72, 34, 3.2, INK, 115)
    spray(c, 222, 820, 220, 180, 68, 28, 3.0, ZARI_DARK, 125)
    gold_dust(c, 225, 42, cx=640, cy=270, rx=560, ry=190, drift=local * 0.08, a=175)

    vignette(c, 0x2C2419, 36)
    fade(c, 1.0 - phase(n, 180, 200), PAPER)
    fade(c, phase(n, 370, 389), PAPER)
