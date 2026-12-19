"""U05 (780–989): Mullai (முல்லை) — monsoon clouds, rain, lightning, ink-brush peacocks."""
from math import cos, pi, sin
import random

from tink.engine import canvas as sk
from tink.engine.brush import (GOLD, INK, PAPER, PEACOCK, bloom, box, dot, ease,
                               fade_to_paper, glow, key, line, mist_band, paint,
                               phase, place, poly, ridge, sky, twig, vignette,
                               wash)


def _lightning(c, x, y, seed, intensity):
    """Sharp forked white-gold lightning bolt illuminating the monsoon sky."""
    if intensity <= 0.02:
        return
    rng = random.Random(seed)
    p = sk.Path().moveTo(x, y)
    cx, cy = x, y
    branches = []
    for i in range(9):
        cx += rng.uniform(-34, 34)
        cy += rng.uniform(26, 40)
        p.lineTo(cx, cy)
        if i in (2, 4, 6):
            branches.append((cx, cy, rng.choice((-1, 1))))
    # Soft atmospheric bloom behind bolt
    c.drawPath(p, paint(0xBFD8FF, 110 * intensity, 10.0, pressure=False))
    c.drawPath(p, paint(0xFFFFFF, 245 * intensity, 2.6, pressure=False))
    for bx, by, side in branches:
        bp = sk.Path().moveTo(bx, by)
        ux, uy = bx, by
        for _ in range(4):
            ux += side * rng.uniform(14, 32)
            uy += rng.uniform(18, 30)
            bp.lineTo(ux, uy)
        c.drawPath(bp, paint(0xE8F1FF, 175 * intensity, 1.5, pressure=False))


def _peacock(c, x, y, scale, fan_open, n, flip=False):
    """Expressive ink-brush Indian peacock with articulated iridescent tail fan (thogai)."""
    with place(c, x, y, scale, flip=flip):
        # Sweeping tail feathers (thogai) fanning wide in the monsoon joy
        n_feathers = 15
        base_r = 136 * (0.48 + 0.52 * fan_open)
        # Soft lush background wash tying the fan feathers into one cohesive sweep
        fan_glow = sk.Path().moveTo(-16, -12)
        for i in range(n_feathers):
            u = (i / (n_feathers - 1)) * 2.0 - 1.0
            rad = (u * (24 + 58 * fan_open) - 90) * pi / 180
            fl = base_r * (0.98 - 0.14 * abs(u))
            fan_glow.lineTo(-16 + cos(rad) * fl, -14 + sin(rad) * fl)
        fan_glow.close()
        c.drawPath(fan_glow, paint(0x164E4D, 118))

        for i in range(n_feathers):
            u = (i / (n_feathers - 1)) * 2.0 - 1.0  # -1..1
            spread_ang = u * (24 + 58 * fan_open) + sin(n * 0.06 + i * 0.6) * 2.2
            rad = (spread_ang - 90) * pi / 180
            fl = base_r * (1.0 - 0.14 * abs(u))
            tx = -16 + cos(rad) * fl
            ty = -14 + sin(rad) * fl
            # Shaft stroke
            line(c, -16, -14, tx, ty, 1.5, 0x164143, 195)
            # Layered teal/emerald wash plume around shaft
            p_ang = rad
            px1 = tx - cos(p_ang) * 28 - sin(p_ang) * 13
            py1 = ty - sin(p_ang) * 28 + cos(p_ang) * 13
            px2 = tx - cos(p_ang) * 28 + sin(p_ang) * 13
            py2 = ty - sin(p_ang) * 28 - cos(p_ang) * 13
            poly(c, [(-16, -14), (px1, py1), (tx, ty), (px2, py2)],
                 0x195B58 if i % 2 else 0x227368, 138)
            # Iridescent bronze-gold & deep indigo eye-spot (peacock ocellus)
            dot(c, tx, ty, 10.8, 8.4, 0xB98D2F, 222)
            dot(c, tx, ty, 7.2, 5.6, 0x1C6E6A, 228)
            dot(c, tx, ty, 4.0, 3.4, 0x142A5E, 244)
            dot(c, tx + 1.2, ty - 1.0, 1.3, 1.3, 0x8EE4DF, 215)

        # Slender legs grounded on the branch/ridge
        line(c, -6, 12, -10, 56, 2.8, 0x11181C, 240)
        line(c, 8, 12, 12, 56, 2.8, 0x11181C, 240)

        # Body silhouette in deep peacock blue-ink
        body = (
            sk.Path()
            .moveTo(-28, 6)
            .cubicTo(-16, -24, 18, -22, 28, -2)
            .cubicTo(16, 18, -14, 22, -28, 6)
        )
        c.drawPath(body, paint(0x0F2636, 248))
        # Subtle turquoise sheen across breast
        dot(c, 8, -4, 13, 11, 0x1B5C6E, 140)

        # S-curved graceful neck & calling head
        call_lift = sin(n * 0.08) * 5
        neck = (
            sk.Path()
            .moveTo(16, -12)
            .cubicTo(38, -26, 20, -64 + call_lift, 32, -82 + call_lift)
        )
        c.drawPath(neck, paint(0x0F3B5C, 250, 9.5, pressure=False))
        head_x, head_y = 33, -84 + call_lift
        dot(c, head_x, head_y, 8.2, 6.8, 0x0E3A5E, 250)
        # Beak angled skyward toward the rain
        poly(c, [(head_x + 6, head_y - 2), (head_x + 20, head_y - 6), (head_x + 7, head_y + 3)],
             0xE3C27A, 242)
        dot(c, head_x + 2, head_y - 1.5, 1.5, 1.5, 0xF9F5EA, 240)
        # Crown crest (three delicate fan plumes)
        for ang in (-125, -108, -90):
            rad = ang * pi / 180
            cx2 = head_x + cos(rad) * 20
            cy2 = head_y + sin(rad) * 20
            line(c, head_x - 2, head_y - 5, cx2, cy2, 1.1, 0x112536, 235)
            dot(c, cx2, cy2, 2.5, 2.5, 0x2F8B8A, 240)


def draw(c, n: int):
    local = n - 780

    # Two brief dramatic lightning flashes inside the monsoon sequence
    flash1 = max(0.0, 1.0 - abs(local - 74) / 7.0)
    flash2 = max(0.0, 1.0 - abs(local - 148) / 6.0)
    flash = max(flash1, flash2 * 0.85)

    # Stormy slate-indigo sky brightening briefly during lightning strikes
    top_col = 0x1B2636 if flash < 0.05 else 0x4C607B
    mid_col = 0x2D3E52 if flash < 0.05 else 0x6A82A0
    bot_col = 0x476168 if flash < 0.05 else 0x8BA3B4
    sky(c, top_col, mid_col, bot_col, positions=(0.0, 0.55, 1.0))

    # Heavy rolling monsoon thunderheads painted with ink blooms
    for i, (cx, cy, r, spd) in enumerate((
        (160, 74, 155, 0.55),
        (420, 62, 175, 0.42),
        (720, 82, 190, 0.48),
        (1040, 68, 165, 0.52),
        (1240, 92, 145, 0.44),
    )):
        px = (cx + local * spd) % 1540 - 130
        bloom(c, px, cy, r, 0x111722 if i % 2 else 0x1C2836, 501 + i, a=125)
    # Soft backlit silver-blue under-glow on thunderclouds
    glow(c, 580, 155, 290, 0x7BA0BA, 42 + 125 * flash)

    # Forked lightning bolts
    if flash1 > 0.05:
        _lightning(c, 355, 68, 551, flash1)
    if flash2 > 0.05:
        _lightning(c, 925, 58, 552, flash2 * 0.9)

    # Distant wet forest ridges
    ridge(c, 338, 48, 511, 0x293D42, a=210, freq=0.006, haze_rgb=0x4E686F)
    ridge(c, 392, 34, 512, 0x162426, a=242, freq=0.0075, haze_rgb=0x2B4146)

    # Subtle yellow-gold kondrai (golden shower) blossom dots along the lower forest edge
    rng = random.Random(522)
    for _ in range(32):
        kx = rng.uniform(40, 1240)
        ky = rng.uniform(378, 446)
        dot(c, kx, ky, rng.uniform(2.2, 4.8), rng.uniform(2.2, 4.4), 0xD4A63B, rng.uniform(65, 135))

    # Grounded mossy rock / forest terrace where the peacocks dance
    terrace = [
        (-40, 560), (-40, 442), (180, 434), (420, 446),
        (680, 456), (920, 432), (1140, 440), (1320, 455), (1320, 560),
    ]
    poly(c, terrace, 0x0F1718, 252)

    # Curved forest branch rising on the right for the second peacock
    twig(c, [(1310, 438), (1140, 412), (985, 396), (865, 408)], 18, 0x121A1B, 540, a=245, dry=6)

    # Main dancing peacock fanning its iridescent tail in the monsoon rain
    fan = ease(phase(local, 12, 92))
    _peacock(c, 455, 396, 1.18, fan, local, flip=False)

    # Second peacock perched slightly higher on the right answering the call
    fan2 = ease(phase(local, 34, 118)) * 0.85
    _peacock(c, 985, 356, 0.86, fan2, local + 26, flip=True)

    # Slanting silver-white monsoon rain streaks across the entire canvas
    rng_r = random.Random(590)
    for i in range(180):
        base_x = rng_r.uniform(-100, 1420)
        base_y = rng_r.uniform(-80, 540)
        spd = rng_r.uniform(13.0, 21.0)
        rlen = rng_r.uniform(22.0, 44.0)
        rx = (base_x - local * spd * 0.32) % 1460 - 90
        ry = (base_y + local * spd) % 660 - 60
        alpha = rng_r.uniform(35, 92) + 42 * flash
        line(c, rx, ry, rx - rlen * 0.32, ry + rlen, rng_r.uniform(0.6, 1.2), 0xDCEAF4, alpha)

    if flash > 0.08:
        box(c, 0, 0, 1280, 540, 0xEBF3FF, flash * 64)

    vignette(c, 0x0B1014, strength=105)
    fade_to_paper(c, 1.0 - phase(n, 780, 804), 0xD2D8E2)
    fade_to_paper(c, phase(n, 968, 989), 0xEFDBBA)
