"""U03 (360–569): Kurinji (குறிஞ்சி) — misty Western Ghats, waterfall, neelakurinji blooms."""
from math import cos, pi, sin
import random

from tink.engine import canvas as sk
from tink.engine.brush import (KURINJI, PAPER, bloom, box, dot, dry_ribbon, ease,
                               fade_to_paper, glow, key, line, mist_band, paint,
                               phase, place, poly, ridge, sky, twig, vignette,
                               wash)


def _kurinji_cluster(c, x, y, scale, grow, sway, seed):
    """Draw a violet-blue Neelakurinji (Strobilanthes kunthiana) flowering stalk."""
    if grow <= 0.01:
        return
    rng = random.Random(seed)
    with place(c, x, y, scale, angle=sway):
        # Stem curving gently upward
        top_x = rng.uniform(-8, 8)
        top_y = -112 * grow
        stem = (
            sk.Path()
            .moveTo(0, 4)
            .quadTo(top_x * 0.4 - 6, -54 * grow, top_x, top_y)
        )
        c.drawPath(stem, paint(0x1E2623, 240, 3.0, pressure=True))

        # Lanceolate dark-green leaves along lower stalk
        for side in (-1, 1):
            for ly in (-24, -46, -66):
                if -ly > 90 * grow:
                    continue
                leaf_len = (34 - abs(ly) * 0.18) * grow
                lp = (
                    sk.Path()
                    .moveTo(0, ly)
                    .quadTo(side * leaf_len * 0.6, ly - 14, side * leaf_len, ly + 4)
                    .quadTo(side * leaf_len * 0.5, ly + 8, 0, ly + 3)
                )
                c.drawPath(lp, paint(0x20312C, 228))

        # Stacked violet-indigo bell blossoms crowning the stalk
        bud_progress = ease((grow - 0.15) / 0.85)
        if bud_progress > 0.01:
            glow(c, top_x, top_y + 18, 42 * bud_progress, 0x7A68C8, 72 * bud_progress)
            for tier in range(7):
                u = tier / 6
                by = top_y + u * 44
                spread = (1.0 - abs(u - 0.45) * 1.1) * 18
                count = 3 if tier in (1, 2, 3, 4) else 2
                for j in range(count):
                    ox = ((j - (count - 1) / 2) * spread) + rng.uniform(-2.5, 2.5)
                    oy = by + rng.uniform(-2.5, 2.5)
                    r = (8.5 - u * 1.4) * bud_progress
                    hue = (0x5D4BA8, 0x715EC4, 0x4A3A8C, 0x8978D6)[(tier + j) % 4]
                    petal = (
                        sk.Path()
                        .moveTo(ox, oy - r * 0.9)
                        .cubicTo(ox - r * 1.1, oy - r * 0.1, ox - r * 0.8, oy + r * 0.9, ox, oy + r * 0.85)
                        .cubicTo(ox + r * 0.8, oy + r * 0.9, ox + r * 1.1, oy - r * 0.1, ox, oy - r * 0.9)
                    )
                    c.drawPath(petal, paint(hue, 225))
                    dot(c, ox, oy, r * 0.28, r * 0.28, 0xE6DFFF, 165 * bud_progress)


def _waterfall(c, x, top_y, bottom_y, w, local):
    """Organic tapered silver-white cascade spilling over a rocky lip into valley mist."""
    # Soft curved cascade silhouette (narrower crest, widening slightly as it falls)
    fall = (
        sk.Path()
        .moveTo(x - w * 0.34, top_y)
        .cubicTo(x - w * 0.48, (top_y + bottom_y) * 0.5, x - w * 0.62, bottom_y - 18, x - w * 0.72, bottom_y + 6)
        .lineTo(x + w * 0.72, bottom_y + 6)
        .cubicTo(x + w * 0.62, bottom_y - 18, x + w * 0.48, (top_y + bottom_y) * 0.5, x + w * 0.34, top_y)
        .quadTo(x, top_y - 8, x - w * 0.34, top_y)
        .close()
    )
    grad = wash((x, top_y - 6), (x, bottom_y + 8),
                (0xF7F9FC, 185), (0xC9D5EB, 128), (0xEDF2FA, 195), (0xF7F9FD, 20))
    c.drawPath(fall, paint(grad, 255))

    # Animated curved falling ink-white ribbons widening subtly downward
    rng = random.Random(331)
    for i in range(22):
        frac = rng.uniform(-0.42, 0.42)
        speed = rng.uniform(4.2, 7.6)
        seg_len = rng.uniform(34, 92)
        offset = rng.uniform(0, 320)
        ry = top_y + ((local * speed + offset) % (bottom_y - top_y + seg_len)) - seg_len
        y0, y1 = max(top_y, ry), min(bottom_y - 4, ry + seg_len)
        if y1 > y0:
            u0 = (y0 - top_y) / max(1, bottom_y - top_y)
            u1 = (y1 - top_y) / max(1, bottom_y - top_y)
            x0 = x + frac * w * (0.72 + u0 * 0.65)
            x1 = x + frac * w * (0.72 + u1 * 0.65)
            col = 0xFFFFFF if i % 3 else 0xC6D4EA
            fade = (1.0 - max(0.0, u1 - 0.72) * 2.5)
            line(c, x0, y0, x1, y1, rng.uniform(1.0, 2.5), col, rng.uniform(100, 210) * fade)

    # Dark boulder shoulders hugging the waterfall lip
    poly(c, [(x - w * 0.9, top_y + 18), (x - w * 0.36, top_y - 4), (x - w * 0.25, top_y + 22)], 0x2A314D, 235)
    poly(c, [(x + w * 0.9, top_y + 18), (x + w * 0.36, top_y - 4), (x + w * 0.25, top_y + 22)], 0x2A314D, 235)

    # Soft billowing mist clouds completely dissolving the bottom edge
    glow(c, x, bottom_y - 2, 155, 0xEDF1F8, 165)
    bloom(c, x - 34, bottom_y - 6, 72, 0xEEF2F9, 340, a=118)
    bloom(c, x + 36, bottom_y - 10, 78, 0xF4F7FC, 341, a=112)
    bloom(c, x, bottom_y + 4, 88, 0xE6ECF6, 342, a=118)
    for j in range(16):
        ang = j * 0.45 + local * 0.05
        sx = x + cos(ang) * (20 + (j % 5) * 18)
        sy = bottom_y - 14 - abs(sin(ang * 1.4)) * 38 - ((local * 1.1 + j * 13) % 26)
        dot(c, sx, sy, 2.1, 2.1, 0xFFFFFF, 145)


def draw(c, n: int):
    local = n - 360
    t = local / 210.0

    # Cool silver-violet Himalayan/Western Ghats mist sky
    sky(
        c,
        0xDCE2EE,
        0xC7CFE2,
        0xA5B1CF,
        0x6B749C,
        positions=(0.0, 0.35, 0.68, 1.0),
    )

    # Pale diffuse monsoon sun veiled behind high peaks
    sun_x = 460 + t * 18
    sun_y = 148
    glow(c, sun_x, sun_y, 210, 0xF6F7FC, 118)
    dot(c, sun_x, sun_y, 44, 44, 0xF9F9FD, 150)

    # Layered receding Nilgiri / Western Ghats ranges (atmospheric parallax)
    shift = t * 28
    ridge(c, 265, 92, 311, 0x8C96B8, a=185, x0=-80 - shift * 0.25, x1=1380, freq=0.0046, haze_rgb=0xDCE2EE)
    mist_band(c, 340 + local * 0.35, 248, 520, 34, 0xECEFF7, 321, a=72)
    mist_band(c, 960 - local * 0.28, 272, 460, 28, 0xE8ECF6, 322, a=66)

    ridge(c, 322, 86, 317, 0x555E83, a=225, x0=-80 - shift * 0.5, x1=1380, freq=0.0055, haze_rgb=0xB7C0DA)
    # Main dark cliff escarpment carrying the waterfall
    ridge(c, 368, 72, 329, 0x2F3654, a=242, x0=-80 - shift * 0.8, x1=1380, freq=0.0068, haze_rgb=0x6A759E)

    # Cascading waterfall tumbling off the middle ridge
    wf_x = 768 - shift * 0.75
    _waterfall(c, wf_x, 262, 462, 54, local)

    # Horizontal drifting cloud ribbons wrapping around the falls
    mist_band(c, 580 + local * 0.55, 362, 540, 28, 0xF0F3FA, 350, a=86)
    mist_band(c, 890 - local * 0.42, 438, 600, 38, 0xEAEFF8, 351, a=96)

    # Foreground rocky ledge on the left where the kurinji shrubs bloom
    ledge = [
        (-40, 560), (-40, 405), (90, 388), (210, 412),
        (335, 430), (470, 468), (585, 515), (650, 560),
    ]
    poly(c, ledge, 0x1B1D2C, 250)
    dry_ribbon(c, [(20, 412), (165, 402), (310, 436), (455, 472)], 12, 0x4A4C6E, 361, a=145, strands=5)

    # Foreground right dark bamboo & hill edge framing the waterfall
    ledge_r = [(1320, 560), (1320, 418), (1180, 438), (1055, 488), (960, 560)]
    poly(c, ledge_r, 0x191B29, 248)

    # Wild overlapping clusters of violet-blue Neelakurinji at varied heights & lean angles
    clusters = (
        (64, 412, 1.45, 0, -9, 401),
        (132, 418, 0.96, 8, 7, 402),
        (178, 424, 1.28, 12, -5, 403),
        (246, 434, 0.88, 18, 11, 404),
        (298, 444, 1.12, 24, -4, 405),
        (366, 462, 0.78, 32, 10, 408),
        (432, 482, 0.68, 40, -6, 409),
        (1122, 468, 0.86, 28, -9, 406),
        (1178, 446, 1.24, 18, 5, 407),
        (1234, 436, 1.42, 10, -7, 410),
    )
    for cx, cy, sc, delay, lean, seed in clusters:
        grow = phase(local, delay, delay + 54)
        sway = lean + sin(local * 0.045 + seed) * 3.8
        _kurinji_cluster(c, cx, cy, sc, grow, sway, seed)

    # Drifting violet pollen / mountain mist petals across the valley
    rng = random.Random(399)
    for _ in range(26):
        px = (rng.uniform(0, 1280) + local * rng.uniform(0.6, 1.5)) % 1340 - 30
        py = rng.uniform(120, 500) + sin(local * 0.05 + px * 0.01) * 14
        col = 0xE6DFFF if rng.random() < 0.6 else 0x8F7EE0
        dot(c, px, py, rng.uniform(1.4, 2.8), rng.uniform(1.0, 2.0), col, rng.uniform(95, 190))

    vignette(c, 0x1D2036, strength=78)
    fade_to_paper(c, 1.0 - phase(n, 360, 382), 0xE7EAF0)
    fade_to_paper(c, phase(n, 548, 569), 0xF5ECDC)
