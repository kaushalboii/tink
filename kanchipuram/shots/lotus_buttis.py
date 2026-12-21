"""K07 (1320–1529): Lotus & Vine Buttis — woven diamond lattices bloom into gilded sumi-e lotuses."""
from math import cos, pi, sin

from kanchipuram.paint import (CHARCOAL, INK, PAPER, ZARI_DARK, ZARI_GLINT,
                               ZARI_MID, dot, draw_lotus, fade, glow,
                               gold_dust, ink_bank, line, paper_margins, phase,
                               poly, rice_paper, spray, sweep, vignette,
                               zari_thread)


def _vine_scroll(c, x0, y0, x1, y1, seed, prog, side=1):
    if prog <= 0.02:
        return
    steps = max(2, int(24 * prog))
    pts = []
    for i in range(steps + 1):
        u = i / 24.0
        px = x0 + (x1 - x0) * u + sin(u * pi * 2.0) * 28 * side
        py = y0 + (y1 - y0) * u + cos(u * pi * 2.0) * 18
        pts.append((px, py))
    zari_thread(c, pts, w=2.0, a=215, glint=0.72)
    if prog > 0.6:
        lx, ly = pts[-1]
        dot(c, lx, ly, 3.4, 3.4, ZARI_GLINT, 240)


def draw(c, n: int):
    local = n - 1320
    t = local / 210.0

    rice_paper(c, PAPER, 0xD0C6B6, 44, seed=707)
    ink_bank(c, 640, 270, 720, 260, 0xC6BCAE, 71, a=44)
    paper_margins(c, ink_a=38, gold_a=125)

    # Fine diagonal diamond lattice (Traditional Kanchipuram kattam / thamarai grid)
    grid_a = phase(local, 0, 48)
    if grid_a > 0.02:
        for d in range(-600, 1900, 118):
            line(c, d, 24, d + 492, 516, 0.85, CHARCOAL, 46 * grid_a, pressure=False)
            line(c, d, 516, d + 492, 24, 0.85, CHARCOAL, 46 * grid_a, pressure=False)
        # Delicate gold intersections
        for gx in range(168, 1160, 118):
            for gy in (148, 270, 392):
                dot(c, gx, gy, 2.2, 2.2, ZARI_MID, 170 * grid_a)

    # Delicate gold vine threads connecting hero lotus to flanking buttis
    vine_p = phase(local, 34, 138)
    _vine_scroll(c, 640, 270, 300, 180, 711, vine_p, side=1)
    _vine_scroll(c, 640, 270, 980, 180, 712, vine_p, side=-1)
    _vine_scroll(c, 640, 270, 320, 368, 713, vine_p, side=-1)
    _vine_scroll(c, 640, 270, 960, 368, 714, vine_p, side=1)

    # Outer diamond zari framing medallions around central hero lotus
    frame_p = phase(local, 22, 120)
    if frame_p > 0.02:
        r = 128 * frame_p
        poly(c, [(640, 270 - r), (640 + r * 1.15, 270), (640, 270 + r), (640 - r * 1.15, 270)],
             None, a=210 * frame_p, w=2.2, edge=ZARI_MID, pressure=False)
        r2 = 144 * frame_p
        poly(c, [(640, 270 - r2), (640 + r2 * 1.15, 270), (640, 270 + r2), (640 - r2 * 1.15, 270)],
             None, a=145 * frame_p, w=1.4, edge=INK, pressure=True)

    # Flanking silk lotus buttis blooming cleanly in rhythm
    flank_p = phase(local, 52, 152)
    drift_ang = sin(local * 0.025) * 3.5
    for cx, cy, sc in ((300, 180, 0.72), (980, 180, 0.72), (320, 368, 0.64), (960, 368, 0.64)):
        draw_lotus(c, cx, cy, scale=sc, bloom=flank_p, angle=-drift_ang)

    # Tiny distant corner buds on wide rice paper margins
    bud_p = phase(local, 78, 168)
    for cx, cy in ((138, 270), (1142, 270)):
        draw_lotus(c, cx, cy, scale=0.42, bloom=bud_p, angle=drift_ang * 1.4)

    # Monumental center sumi-e & molten zari lotus medallion!
    hero_p = phase(local, 10, 128)
    glow(c, 640, 270, 175 * hero_p, ZARI_MID, 72 * hero_p)
    draw_lotus(c, 640, 270, scale=1.68, bloom=hero_p, angle=drift_ang * 0.6, a=248)

    # Graceful flying-white gold accents echoing horizontally across margins
    sweep(c, (100, 270, 240, 246, 360, 294, 460, 270), 6.5, ZARI_MID, 95, 720)
    sweep(c, (1180, 270, 1040, 294, 920, 246, 820, 270), 6.5, ZARI_MID, 95, 721)
    spray(c, 725, 640, 270, 240, 140, 28, 2.4, ZARI_DARK, 90)
    gold_dust(c, 730, 48, cx=640, cy=270, rx=520, ry=195, drift=local * 0.07, a=185)

    vignette(c, 0x2B2217, 36)
    fade(c, 1.0 - phase(n, 1320, 1340), PAPER)
    fade(c, phase(n, 1510, 1529), PAPER)
