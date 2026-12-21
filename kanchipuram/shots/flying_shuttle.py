"""K04 (600–839): The Flying Shuttle — rhythmic wooden naada darting left-right laying molten zari weft."""
from math import cos, pi, sin

from kanchipuram.paint import (CHARCOAL, INK, PAPER, ZARI_DARK, ZARI_GLINT,
                               ZARI_MID, box, draw_shuttle, ease, fade, glow,
                               gold_dust, ink_hatch_rect, line, paper_margins,
                               phase, rice_paper, spray, sweep, vignette,
                               zari_thread)


def draw(c, n: int):
    local = n - 600
    t = local / 240.0

    rice_paper(c, PAPER, 0xD0C7B8, 42, seed=404)
    paper_margins(c, ink_a=38, gold_a=120)

    warp_l, warp_r = 160, 1120
    # Crisp vertical warp threads spanning the canvas
    for i in range(65):
        u = i / 64.0
        x = warp_l + u * (warp_r - warp_l)
        selv = i < 5 or i >= 60
        line(c, x, 14, x, 526, 1.4 if selv else 0.85,
             ZARI_MID if selv else (INK if i % 2 == 0 else CHARCOAL),
             210 if selv else 108, pressure=False)

    # Woven fabric accumulating gracefully from the bottom edge up!
    passes = 8
    pass_len = 240.0 / passes  # 30 frames per shuttle throw (1.0 s per rhythmic throw!)
    cur_pass = min(passes - 1, int(local / pass_len))
    pass_u = min(1.0, (local - cur_pass * pass_len) / pass_len)
    pass_e = ease(pass_u)

    row_h = 24
    base_y = 480
    # Draw completed woven rows
    for p in range(cur_pass):
        ry = base_y - p * row_h
        is_gold_band = (p % 3 == 1)
        box(c, warp_l, ry - row_h + 2, warp_r - warp_l, row_h - 3,
            0x201B19 if not is_gold_band else ZARI_DARK, 226 if not is_gold_band else 198)
        ink_hatch_rect(c, warp_l, ry - row_h + 2, warp_r - warp_l, row_h - 3,
                       step=6, col=ZARI_MID if is_gold_band else 0x5E5850, a=180 if is_gold_band else 105, lw=1.1, seed=410 + p)
        # Shimmering gold weft thread divider line
        line(c, warp_l, ry - row_h + 2, warp_r, ry - row_h + 2,
             2.0 if is_gold_band else 1.1, ZARI_GLINT if is_gold_band else ZARI_MID, 235 if is_gold_band else 160, pressure=False)

    # Active flying shuttle throw!
    going_right = (cur_pass % 2 == 0)
    sx = (warp_l - 80) + pass_e * ((warp_r + 80) - (warp_l - 80)) if going_right else (warp_r + 80) - pass_e * ((warp_r + 80) - (warp_l - 80))
    sy = base_y - cur_pass * row_h - row_h * 0.65 - sin(pass_u * pi) * 18.0

    # Active zari weft thread pulled tightly behind the flying shuttle
    anchor_x = warp_l if going_right else warp_r
    trail_pts = []
    for k in range(18):
        fu = k / 17.0
        px = anchor_x + (sx - anchor_x) * fu
        py = (base_y - cur_pass * row_h - row_h * 0.35) + sin(fu * pi) * (-8.0 if going_right else 8.0) * (1.0 - pass_u * 0.5)
        trail_pts.append((px, py))
    zari_thread(c, trail_pts, w=3.2, a=245, glint=0.95)

    # Energetic sumi-e speed brush strokes flying off the shuttle tail
    dir_sign = 1.0 if going_right else -1.0
    if 0.08 < pass_u < 0.92:
        sweep(c, (
            sx - dir_sign * 42, sy,
            sx - dir_sign * 130, sy - 6,
            sx - dir_sign * 210, sy + 5,
            sx - dir_sign * 285, sy,
        ), 10.5, ZARI_MID, 145, 420 + cur_pass)
        sweep(c, (
            sx - dir_sign * 34, sy + 16,
            sx - dir_sign * 105, sy + 20,
            sx - dir_sign * 170, sy + 12,
            sx - dir_sign * 235, sy + 18,
        ), 5.0, CHARCOAL, 95, 430 + cur_pass)
        spray(c, 440 + cur_pass, sx - dir_sign * 95, sy, 68, 16, 18, 2.3, ZARI_DARK, 115)

    # Hero wooden boat shuttle (slightly angled along arc of flight!)
    tilt = (-4.5 + 9.0 * pass_u) * dir_sign
    draw_shuttle(c, sx, sy, scale=1.22, angle=tilt, flip=not going_right, thread_left=going_right)

    # Soft rhythmic beater-frame shadow bar pulsing near top on beat
    beat = max(0.0, sin((pass_u - 0.85) * pi / 0.15)) if pass_u > 0.85 else 0.0
    if beat > 0.05:
        glow(c, 640, base_y - cur_pass * row_h - 10, 460, ZARI_MID, 55 * beat)
        line(c, warp_l - 20, base_y - cur_pass * row_h - 10, warp_r + 20, base_y - cur_pass * row_h - 10,
             2.8, ZARI_GLINT, 195 * beat, pressure=False)

    gold_dust(c, 455, 32, cx=640, cy=250, rx=510, ry=165, drift=local * 0.09, a=165)
    vignette(c, 0x2C2419, 34)
    fade(c, 1.0 - phase(n, 600, 620), PAPER)
    fade(c, phase(n, 820, 839), PAPER)
