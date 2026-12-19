"""U04 (570–779): Marudam (மருதம்) — dawn paddy fields, lotus pond, cranes & gopuram."""
from math import cos, pi, sin
import random

from tink.engine import canvas as sk
from tink.engine.brush import (GOLD, INK, LEAF, LOTUS, PAPER, blend, bloom, box,
                               dot, ease, fade_to_paper, glow, key, line,
                               mist_band, paint, phase, place, poly, ridge,
                               sky, vignette, wash)


def _gopuram(c, x, y, scale, alpha=1.0):
    """Distant Chola/Dravidian temple tower silhouette rising through dawn mist."""
    with place(c, x, y, scale):
        tiers = [
            (46, 18), (39, 14), (33, 13), (27, 12), (21, 11), (16, 10), (11, 9),
        ]
        cy = 0
        for w, h in tiers:
            poly(c, [(-w, cy), (w, cy), (w * 0.88, cy - h), (-w * 0.88, cy - h)], 0x35413E, 175 * alpha)
            cy -= h
        # Shikhara barrel vault cap & kalasam finials
        poly(c, [(-13, cy), (13, cy), (9, cy - 11), (0, cy - 15), (-9, cy - 11)], 0x2B3734, 185 * alpha)
        for fx in (-5, 0, 5):
            line(c, fx, cy - 14, fx, cy - 22, 1.3, 0x2B3734, 180 * alpha)


def _palmyra(c, x, y, h, tilt, n, a=200):
    with place(c, x, y, 1.0):
        sway = sin(n * 0.035 + x * 0.02) * 3.5
        tx, ty = tilt * h * 0.16 + sway, -h
        trunk = sk.Path().moveTo(0, 0).quadTo(tx * 0.35, -h * 0.52, tx, ty)
        c.drawPath(trunk, paint(0x28322E, a, 3.8, pressure=False))
        for ang in (-168, -142, -114, -84, -54, -22, 8, 34):
            rad = ang * pi / 180
            reach = h * 0.27
            mx = tx + cos(rad) * reach * 0.62
            my = ty + sin(rad) * reach * 0.58 - 6
            fx = tx + cos(rad) * reach
            fy = ty + sin(rad) * reach * 0.68 + 8
            frond = sk.Path().moveTo(tx, ty).quadTo(mx, my, fx, fy)
            c.drawPath(frond, paint(0x28322E, a * 0.94, 2.2, pressure=False))
            # Fan tip wisps for authentic Tamil palmyra silhouette
            for off in (-0.18, 0.0, 0.18):
                wx = tx + cos(rad + off) * reach * 1.15
                wy = ty + sin(rad + off) * reach * 0.8 + 10
                line(c, mx, my, wx, wy, 1.0, 0x28322E, a * 0.78)


def _lotus_flower(c, x, y, scale, open_t, sway=0.0):
    """Layered blush-vermilion lotus blossom opening above dark lily pads."""
    with place(c, x, y, scale, angle=sway):
        # Soft floating reflection beneath the bloom
        glow(c, 0, 14, 34, 0xD8828B, 52)
        spread = 0.45 + 0.55 * open_t
        # Outer petals
        for i in (-2, -1, 0, 1, 2):
            ang = i * 24 * spread
            with place(c, 0, 0, 1.0, angle=ang):
                h = 34 - abs(i) * 4.5
                w = 10.5
                col = blend(0xC95264, 0xF3BAC2, 0.25 if i % 2 else 0.48)
                p = (
                    sk.Path()
                    .moveTo(0, 4)
                    .cubicTo(-w, -h * 0.35, -w * 0.8, -h * 0.85, 0, -h)
                    .cubicTo(w * 0.8, -h * 0.85, w, -h * 0.35, 0, 4)
                )
                c.drawPath(p, paint(col, 232))
                c.drawPath(p, paint(0x7B2D3E, 145, 1.0, pressure=False))
        # Inner pale cream petals + golden stamen glow
        for i in (-1, 0, 1):
            with place(c, 0, -1, 0.72, angle=i * 15 * spread):
                p = (
                    sk.Path()
                    .moveTo(0, 3)
                    .cubicTo(-9, -12, -7, -26, 0, -32)
                    .cubicTo(7, -26, 9, -12, 0, 3)
                )
                c.drawPath(p, paint(0xFCE0E2, 238))
        glow(c, 0, -11, 10, 0xF7CF5D, 145 * open_t)
        dot(c, 0, -10, 4.5, 2.8, 0xE5AD34, 215)


def _crane_wading(c, x, y, scale, bob, n):
    """Graceful white sarus/egret wading in the calm lotus pond."""
    with place(c, x, y, scale):
        # Slender stilt legs & water reflection
        line(c, -4, 0, -8, 52, 2.0, 0x242A2B, 220)
        line(c, 8, 0, 12, 52, 2.0, 0x242A2B, 220)
        dot(c, 2, 52, 22, 3.2, 0xE7ECED, 115, w=1.0, pressure=False)
        # Soft mirrored silhouette in pond
        dot(c, 2, 72, 24, 14, 0xF2EDE1, 48)
        # Plumage body
        body = (
            sk.Path()
            .moveTo(-36, -6)
            .cubicTo(-18, -22, 18, -18, 32, -2)
            .cubicTo(16, 12, -16, 12, -36, -6)
        )
        c.drawPath(body, paint(0xFAF7F0, 245))
        c.drawPath(body, paint(0x283232, 195, 1.5, pressure=True))
        # Dark tail wing tip
        poly(c, [(-38, -6), (-22, -2), (-29, 8)], 0x283034, 225)
        # S-curved neck gently dipping toward the pond
        neck_x = 46 + bob * 10
        neck_y = -48 + bob * 26
        neck = (
            sk.Path()
            .moveTo(26, -6)
            .cubicTo(48, -16, 30, neck_y + 12, neck_x, neck_y)
        )
        c.drawPath(neck, paint(0xFAF7F0, 245, 7.2, pressure=False))
        c.drawPath(neck, paint(0x283232, 185, 1.3, pressure=False))
        dot(c, neck_x + 2, neck_y, 7.2, 5.4, 0xFAF7F0, 248)
        dot(c, neck_x + 2, neck_y, 7.2, 5.4, 0x283232, 185, w=1.0, pressure=False)
        # Vermilion beak & eye
        poly(c, [(neck_x + 7, neck_y - 2), (neck_x + 24, neck_y + 3 + bob * 6), (neck_x + 7, neck_y + 3)],
             0xC8523A, 240)
        dot(c, neck_x + 3, neck_y - 1.5, 1.4, 1.4, INK, 245)


def _crane_flying(c, x, y, s, flap):
    wy = sin(flap) * 18 * s
    with place(c, x, y, s):
        # Trailing slender legs
        line(c, -28, 3, -52, 7, 1.5, 0x353D3E, 210)
        # Streamlined white body & forward neck
        line(c, -26, 0, 26, -3, 5.0, 0xFCF8EE, 240, pressure=False)
        line(c, 22, -3, 38, -2, 2.0, 0xC8523A, 230)
        # Sweeping arched wings with dark ink trailing feathers
        up_wing = sk.Path().moveTo(-6, -2).quadTo(-18, -22 - wy, 12, -26 - wy * 1.1).quadTo(18, -10, 4, -2)
        c.drawPath(up_wing, paint(0xFCF8EE, 235))
        c.drawPath(up_wing, paint(0x283034, 210, 1.5, pressure=False))
        lo_wing = sk.Path().moveTo(-6, 1).quadTo(-14, 18 + wy * 0.7, 10, 20 + wy * 0.8).quadTo(14, 6, 4, 1)
        c.drawPath(lo_wing, paint(0xEDE7DA, 210))
        c.drawPath(lo_wing, paint(0x283034, 175, 1.2, pressure=False))


def draw(c, n: int):
    local = n - 570
    t = local / 210.0

    # Luminous golden-ivory Tamil morning sky
    sky(
        c,
        0xF5E7CE,
        0xF8E3BA,
        0xE9E4CC,
        0xBFD0B8,
        positions=(0.0, 0.36, 0.65, 1.0),
    )

    # Soft morning sun rising over the rice plains
    sun_x = 840
    sun_y = 225 - t * 34
    glow(c, sun_x, sun_y, 240, 0xFCE09A, 108)
    dot(c, sun_x, sun_y, 50, 50, 0xFFF2CC, 215)

    # Distant tree line, palmyra silhouettes & Chola gopuram emerging from dawn mist
    mist_band(c, 640, 262, 1340, 52, 0xF7EFE0, 410, a=96)
    ridge(c, 286, 22, 412, 0x5B705D, a=175, freq=0.008)
    _gopuram(c, 895, 290, 1.05, alpha=0.88)
    for px, ph, tilt in ((170, 92, -0.3), (235, 112, 0.4), (775, 86, -0.2), (1030, 104, 0.35), (1105, 88, -0.25)):
        _palmyra(c, px, 296, ph, tilt, local, a=175)

    mist_band(c, 420 + local * 0.25, 294, 620, 28, 0xF6F1E2, 415, a=76)

    # Curved terraced green-indigo paddy field banks behind the pond
    paddy_layers = (
        (308, 12, 421, 0x7A9468, 220),
        (334, 16, 422, 0x56734B, 235),
        (356, 14, 423, 0x3D5B3A, 242),
    )
    for y_b, amp, seed, col, a in paddy_layers:
        ridge(c, y_b, amp, seed, col, a=a, freq=0.0045)
    # Subtle golden wind ripples swaying across the paddy tops
    for i in range(18):
        gx = (i * 78 + sin(local * 0.05 + i) * 14) % 1280
        gy = 324 + (i % 3) * 14
        line(c, gx, gy, gx + 18, gy - 8 - sin(local * 0.06 + i) * 3, 1.1, 0xD8CF8C, 90)

    # Calm reflective lotus pond in the foreground
    pond_y = 372
    pond_grad = wash(
        (0, pond_y), (0, 540),
        0xD8D7B9, 0x6F8E86, 0x2F4C50, 0x1E3136,
        positions=(0.0, 0.28, 0.72, 1.0),
    )
    box(c, 0, pond_y, 1280, 180, pond_grad, 255)

    # Organic shimmering sun reflection streaks in the calm pond
    rng_s = random.Random(433)
    for row in range(14):
        u = row / 13
        ry = pond_y + 10 + u * 124
        hw = (28 + u * 78) * rng_s.uniform(0.55, 1.25)
        ox = sin(local * 0.05 + row * 1.7) * (8 + u * 14) + rng_s.uniform(-14, 14)
        line(c, sun_x - hw + ox, ry, sun_x + hw + ox, ry, 1.0 + u * 1.4, 0xFFF0BE, rng_s.uniform(48, 108) * (1 - u * 0.45))

    # Expanding concentric ripples around the wading crane & floating lotuses
    for cx, cy, r0, period, ph in ((395, 456, 16, 75, 0), (885, 466, 14, 90, 28), (640, 488, 12, 84, 52)):
        u = ((local + ph) % period) / period
        rx = r0 + u * 56
        ry = (r0 + u * 56) * 0.22
        dot(c, cx, cy, rx, ry, 0xF5F0DF, (1.0 - u) * 120, w=1.0, pressure=False)

    # Dark wet lotus pads resting on the water surface
    pads = (
        (165, 468, 48, 13), (255, 492, 56, 15), (615, 486, 46, 13),
        (715, 474, 42, 11), (860, 462, 54, 15), (975, 494, 62, 17),
        (1105, 470, 48, 13),
    )
    for px, py, rx, ry in pads:
        dot(c, px, py, rx, ry, 0x223B32, 232)
        dot(c, px, py, rx * 0.85, ry * 0.72, 0x355844, 120)
        # Characteristic notch slit in each lotus pad
        line(c, px, py, px + rx * 0.82, py - ry * 0.35, 2.8, 0x2E4A4E, 210)

    # Blooming lotus flowers opening gently during the shot
    bloom_t = phase(local, 8, 92)
    lotuses = (
        (172, 460, 1.08, 0.0),
        (628, 478, 0.94, 0.5),
        (878, 456, 1.24, 0.2),
        (995, 486, 0.90, 0.8),
        (1112, 464, 0.82, 1.1),
    )
    for lx, ly, sc, delay in lotuses:
        _lotus_flower(c, lx, ly, sc, ease(bloom_t - delay * 0.25), sin(local * 0.04 + lx * 0.01) * 3.0)

    # Wading crane gracefully dipping its neck toward the water
    bob = sin(local * 0.055) * 0.5 + 0.5
    _crane_wading(c, 392, 408, 1.05, bob, local)

    # Pair of white cranes lifting into flight across the golden dawn sky
    fly1_x = 180 + t * 760
    fly1_y = 178 - sin(t * pi) * 42
    _crane_flying(c, fly1_x, fly1_y, 0.88, local * 0.22)
    _crane_flying(c, fly1_x - 86, fly1_y + 24, 0.68, local * 0.22 + 1.1)

    vignette(c, 0x1D2824, strength=65)
    fade_to_paper(c, 1.0 - phase(n, 570, 594), 0xF5ECDC)
    fade_to_paper(c, phase(n, 758, 779), 0xD2D8E2)
