"""K05 (840–1079): Korvai — two contrasting silk fields interlocked by a braided molten gold seam."""
from math import cos, pi, sin

from kanchipuram.paint import (CHARCOAL, INK, PAPER, PAPER_WARM, ZARI_DARK,
                               ZARI_GLINT, ZARI_MID, box, dot, fade, glow,
                               gold_dust, ink_hatch_rect, line, loaded,
                               paper_margins, phase, poly, rice_paper, spray,
                               sweep, vignette, zari_ribbon, zari_thread)


def draw(c, n: int):
    local = n - 840
    t = local / 240.0

    rice_paper(c, PAPER, 0xD1C8B9, 44, seed=505)
    paper_margins(c, ink_a=38, gold_a=125)

    # Opposing woven planes sweep inward symmetrically to meet at the sacred korvai seam!
    close_p = phase(local, 8, 128)
    seam_x = 640
    gap = (1.0 - close_p) * 190.0
    left_edge = seam_x - gap
    right_edge = seam_x + gap

    # Left: deep sumi-e charcoal body silk panel with crisp woven ink hatching
    poly(c, [(64, 96), (left_edge, 96), (left_edge, 444), (64, 444)], 0x1A1718, 238, w=3.2, edge=INK)
    ink_hatch_rect(c, 68, 102, max(10, left_edge - 74), 336, step=10, angle_deg=0, col=0x46403E, a=115, lw=1.0, seed=511)
    ink_hatch_rect(c, 68, 102, max(10, left_edge - 74), 336, step=14, angle_deg=90, col=ZARI_MID, a=44, lw=0.75, seed=512)

    # Right: luminous ivory & fine ink crosshatch silk border panel
    poly(c, [(right_edge, 96), (1216, 96), (1216, 444), (right_edge, 444)], PAPER_WARM, 245, w=3.2, edge=INK)
    ink_hatch_rect(c, right_edge, 102, max(10, 1212 - right_edge), 336, step=10, angle_deg=0, col=0x827B70, a=85, lw=0.9, seed=513)
    ink_hatch_rect(c, right_edge, 102, max(10, 1212 - right_edge), 336, step=14, angle_deg=90, col=ZARI_DARK, a=52, lw=0.8, seed=514)

    # Subtle sumi-e wash bands anchoring the top and bottom border rails
    loaded(c, [(64, 96, 6.0), (640, 96, 5.2), (1216, 96, 6.0)], INK, 235, 521, dry=5)
    loaded(c, [(64, 444, 6.0), (640, 444, 5.2), (1216, 444, 6.0)], INK, 235, 522, dry=5)

    # Radiant interlocking GOLD korvai loops stitching left and right together!
    stitches = 12
    stitch_prog = phase(local, 40, 200)
    drawn = max(0, int(stitches * stitch_prog + 0.99))
    for i in range(drawn):
        sp = max(0.0, min(1.0, (stitch_prog * stitches) - i))
        yy = 122 + i * 26.8
        reach = (24 + gap * 0.65) * sp
        pts = [
            (left_edge - 26 - sin(i) * 4, yy),
            (seam_x - 6, yy + 6.5 * sin(i * 1.6)),
            (right_edge + 26 + sin(i) * 4, yy),
        ]
        if sp < 1.0:
            pts = [pts[0], (pts[0][0] + (pts[2][0] - pts[0][0]) * sp, yy)]
        zari_thread(c, pts, w=3.0 if i % 2 == 0 else 2.2, a=242, glint=0.92)
        if i % 2 == 0 and close_p > 0.72:
            # Signature zigzag korvai diamond knot flashing brightly along the join
            kx = seam_x - 7 + (i / stitches) * 0
            dot(c, kx, yy, 5.2, 5.2, ZARI_DARK, 240 * close_p)
            dot(c, kx, yy, 2.8, 2.8, ZARI_GLINT, 255 * close_p)

    # When both halves kiss tight, a vertical pillar of molten zari gold ignites!
    fuse = phase(local, 122, 185)
    if fuse > 0.02:
        glow(c, seam_x - 7, 270, 120 + 60 * fuse, ZARI_MID, 115 * fuse)
        knots = [
            (seam_x - i * 0.04, 88 + (i / 18.0) * 364, 3.0 + 7.5 * sin(pi * (i / 18.0)))
            for i in range(19)
        ]
        zari_ribbon(c, knots, seed=530, a=int(245 * fuse), glint=True)
        # Sparkling gold interlock chevrons drifting outward
        sweep(c, (seam_x - 24, 150, seam_x - 95, 220, seam_x - 140, 310, seam_x - 210, 390),
              8.0, ZARI_MID, int(115 * fuse), 531)
        sweep(c, (seam_x + 18, 150, seam_x + 88, 220, seam_x + 132, 310, seam_x + 205, 390),
              8.0, ZARI_MID, int(115 * fuse), 532)
        spray(c, 535, seam_x - 6, 270, 44, 130, 36, 3.0, ZARI_GLINT, int(185 * fuse))

    # Subtle pulsing diamond filigree along the left dark silk ground
    if close_p > 0.35:
        da = (close_p - 0.35) / 0.65
        for cx in (200, 340, 470):
            for cy in (190, 340):
                d = 12 * da
                poly(c, [(cx, cy - d), (cx + d, cy), (cx, cy + d), (cx - d, cy)],
                     None, a=185 * da, w=1.4, edge=ZARI_MID, pressure=False)
                dot(c, cx, cy, 2.2, 2.2, ZARI_GLINT, 210 * da)

    gold_dust(c, 540, 36, cx=640, cy=270, rx=340, ry=190, drift=local * 0.08, a=175)
    vignette(c, 0x261E16, 40)
    fade(c, 1.0 - phase(n, 840, 860), PAPER)
    fade(c, phase(n, 1060, 1079), PAPER)
