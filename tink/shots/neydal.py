"""U02 (150–359): Neydal (நெய்தல்) — Coromandel coast, vermilion sun, kattumaram."""
from math import cos, pi, sin
import random

from tink.engine import canvas as sk
from tink.engine.brush import (GOLD, INK, PAPER, VERMILION, blend, bloom, box,
                               dot, ease, fade_to_paper, glow, key, line,
                               mist_band, paint, phase, place, poly, ridge,
                               sky, vignette, wash)


def _seabird(c, x, y, s, flap, a=220, rgb=INK):
    wy = sin(flap) * 8.5 * s
    p = (
        sk.Path()
        .moveTo(x - 16 * s, y + wy)
        .quadTo(x - 7 * s, y - 9 * s + wy * 0.2, x, y)
        .quadTo(x + 7 * s, y - 9 * s + wy * 0.2, x + 16 * s, y + wy)
    )
    c.drawPath(p, paint(rgb, a, max(1.2, 2.0 * s), pressure=False))


def _kattumaram(c, x, y, scale, bob, tilt, n):
    """Traditional Tamil wooden catamaran with curved lateen sail and rowing figure."""
    with place(c, x, y + bob, scale, angle=tilt):
        # Soft dark reflection beneath the hull
        refl = wash((0, 4), (0, 38), (0x1B1416, 120), (0x1B1416, 0))
        poly(c, [(-66, 8), (68, 8), (54, 34), (-52, 34)], refl, a=255)

        # Tied timber logs of the kattumaram curving up at prow & stern
        hull = (
            sk.Path()
            .moveTo(-72, -1)
            .cubicTo(-48, 12, 46, 12, 76, -8)
            .lineTo(80, -3)
            .cubicTo(52, 20, -48, 20, -75, 5)
            .close()
        )
        c.drawPath(hull, paint(0x161214, 248))
        # Subtle golden rim highlight from the sinking sun
        rim = (
            sk.Path()
            .moveTo(-66, -1)
            .cubicTo(-30, 8, 38, 8, 74, -8)
        )
        c.drawPath(rim, paint(0xF0A94E, 175, 1.5, pressure=False))

        # Mast & yardarm
        line(c, -2, 6, -8, -88, 3.2, 0x161214, 248)
        line(c, -28, -94, 44, -22, 2.3, 0x161214, 245)

        # Billowing warm parchment lateen sail breathing in the sea breeze
        billow = 14 + 4.5 * sin(n * 0.08)
        sail = (
            sk.Path()
            .moveTo(-26, -92)
            .cubicTo(-8 + billow, -64, 16 + billow, -42, 42, -24)
            .cubicTo(18, -22, -6, -18, -24, -20)
            .cubicTo(-28, -46, -29, -68, -26, -92)
            .close()
        )
        sail_grad = wash((-28, -90), (42, -22), (0xF7E3BE, 238), (0xE6A164, 224), (0xBC4B32, 212))
        c.drawPath(sail, paint(sail_grad, 255))
        c.drawPath(sail, paint(0x1D1514, 220, 1.8, pressure=True))
        # Horizontal bamboo batten stitch lines
        for t in (0.32, 0.56, 0.78):
            sy = -92 + t * 70
            line(c, -25, sy, -10 + t * 50, sy + 6, 0.9, 0x3D251F, 125)

        # Fisherman figure with conical woven hat & sweeping oar
        line(c, -36, 4, -34, -22, 5.5, 0x161214, 248)  # torso
        dot(c, -33, -29, 5.2, 5.4, 0x161214, 248)       # head
        # Woven cap
        poly(c, [(-44, -32), (-33, -39), (-22, -32)], 0x161214, 245)
        # Animated oar stroke dipping cleanly into the water
        oar_ang = sin(n * 0.14) * 0.34
        ox = -36 + cos(0.7 + oar_ang) * 44
        oy = -8 + sin(0.7 + oar_ang) * 44
        line(c, -34, -14, ox, oy, 2.2, 0x161214, 245)
        dot(c, ox, oy, 4.5, 2.2, 0x161214, 235)
        # Tiny splash ripple where the oar dips
        if oy > 8:
            rip = (sin(n * 0.14) * 0.5 + 0.5)
            dot(c, ox, 14, 8 + rip * 14, 2.2, 0xF7DEAE, 145 * (1 - rip * 0.4), w=1.0, pressure=False)


def draw(c, n: int):
    local = n - 150
    t = local / 210.0

    # Warm dusk wash transitioning from pale saffron sky to deep vermilion horizon
    sky(
        c,
        0xEEDDC3,
        0xF3CF9B,
        0xE99A63,
        0xD4613C,
        0x3B2A35,
        positions=(0.0, 0.36, 0.58, 0.67, 1.0),
    )

    # Sinking vermilion sun with multi-ring atmospheric halo
    sun_x = 695 - t * 24
    sun_y = 248 + t * 54
    sun_r = 68
    glow(c, sun_x, sun_y, 260, 0xF29B4E, 92)
    glow(c, sun_x, sun_y, 145, 0xE65934, 115)
    sun_grad = wash((sun_x, sun_y - sun_r), (sun_x, sun_y + sun_r), 0xF3B151, 0xD7472C, 0xB82A24)
    dot(c, sun_x, sun_y, sun_r, sun_r, sun_grad, 242)

    # Soft inked dusk cloud ribbons drifting slowly past the sun
    for i, (cx, cy, cw, ch, spd) in enumerate((
        (310, 128, 340, 22, 0.25),
        (980, 152, 390, 26, 0.18),
        (680, 198, 290, 16, 0.32),
        (210, 232, 240, 14, 0.22),
    )):
        mist_band(c, (cx - local * spd) % 1480 - 100, cy, cw, ch, 0x4E3234, 200 + i, a=52)
    mist_band(c, sun_x + 42 - local * 0.15, sun_y + 18, 210, 10, 0xF3D4A2, 212, a=44)

    # Distant coastal headland & old Coromandel lighthouse silhouette (firmly grounded)
    ridge(c, 326, 22, 221, 0x2F232C, a=225, x0=-20, x1=430, steps=36, freq=0.011)
    # Rocky point under the lighthouse so tower base sits solidly on land
    poly(c, [(92, 336), (118, 312), (182, 310), (228, 336)], 0x241B23, 240)
    poly(c, [(136, 324), (144, 255), (154, 255), (160, 324)], 0x1E161E, 242)
    box(c, 142, 247, 14, 8, 0x1E161E, 244)
    # Gentle lighthouse beacon pulse
    pulse = 0.55 + 0.45 * sin(local * 0.11)
    glow(c, 149, 250, 26 + pulse * 14, 0xFFE39E, 110 * pulse)

    # Horizon ocean wash
    horizon_y = 330
    sea_grad = wash(
        (0, horizon_y), (0, 540),
        0xC75E3E, 0x5B3540, 0x262030, 0x14131E,
        positions=(0.0, 0.24, 0.62, 1.0),
    )
    box(c, 0, horizon_y, 1280, 220, sea_grad, 255)

    # Shimmering broken sun reflection column across the water
    rng = random.Random(202)
    for row in range(28):
        u = row / 27
        ry = horizon_y + 4 + u * u * 195
        half_w = (54 + u * 125) * (0.65 + 0.35 * sin(row * 1.9 + local * 0.09))
        shimmer = rng.uniform(0.55, 1.1)
        ox = sin(local * 0.07 + row * 1.3) * (6 + u * 16)
        col = blend(0xFFE09E, 0xE25B36, u * 0.7)
        line(c, sun_x - half_w * shimmer + ox, ry, sun_x + half_w * shimmer + ox, ry,
             1.2 + u * 2.8, col, (190 - u * 110) * shimmer)

    # Layered wet-edge ink waves rolling shoreward
    for k in range(7):
        wy = horizon_y + 18 + k * 27
        amp = 3.2 + k * 1.1
        speed = 0.025 + k * 0.008
        p = sk.Path()
        pts = []
        for i in range(65):
            wx = -20 + i * 21
            yy = wy + sin(wx * (0.011 - k * 0.0008) + local * speed + k * 1.4) * amp
            yy += cos(wx * 0.027 - local * speed * 0.6) * amp * 0.35
            pts.append((wx, yy))
        p.moveTo(*pts[0])
        for pt in pts[1:]:
            p.lineTo(*pt)
        w_thick = 1.1 + k * 0.36
        c.drawPath(p, paint(0x13111A, 78 + k * 24, w_thick, pressure=False))
        # Subtle white-gold crest highlight on nearer waves
        if k >= 2:
            c.drawPath(p, paint(0xF6D39A, 34 + k * 7, 0.75, pressure=False))

    # Kattumaram crossing steadily right-to-left toward the sinking sun
    boat_x = 920 - t * 390
    boat_y = 398 + sin(local * 0.055) * 4.5
    boat_bob = sin(local * 0.09) * 3.8
    boat_tilt = cos(local * 0.07) * 2.1
    _kattumaram(c, boat_x, boat_y, 1.08, boat_bob, boat_tilt, local)

    # Distant second catamaran silhouette on the far horizon
    _kattumaram(c, 330 + t * 85, 346, 0.38, sin(local * 0.07) * 1.5, 1.0, local + 40)

    # Arcing seabirds crossing the warm sky
    birds = (
        (180, 128, 0.92, 1.4, 0.0),
        (225, 114, 0.70, 1.35, 1.2),
        (268, 134, 0.62, 1.3, 2.3),
        (910, 178, 0.78, -0.95, 0.6),
        (962, 166, 0.56, -0.9, 1.9),
    )
    for bx, by, s, spd, ph in birds:
        px = (bx + local * spd) % 1400 - 60
        py = by + sin(local * 0.04 + ph) * 11
        _seabird(c, px, py, s, local * 0.21 + ph, a=215)

    # Foreground dark palmyra fronds framing the extreme left edge for depth
    with place(c, 36, 535, 1.0):
        sway = sin(local * 0.04) * 0.05
        c.rotate(-12 + sway * 18)
        line(c, 0, 20, -4, -210, 6.5, 0x100D10, 240, pressure=True)
        for ang in (-58, -32, -8, 18, 42, 66):
            rad = ang * pi / 180
            fx, fy = cos(rad) * 76, -198 + sin(rad) * 44
            line(c, -3, -198, fx, fy, 2.2, 0x100D10, 225)
            for j in range(1, 7):
                u = j / 6
                lx = -3 + (fx + 3) * u
                ly = -198 + (fy + 198) * u
                line(c, lx, ly, lx + cos(rad + 0.5) * 20, ly + 18, 1.1, 0x100D10, 200)

    vignette(c, 0x170E11, strength=85)
    fade_to_paper(c, 1.0 - phase(n, 150, 174), 0xF3E6CE)
    fade_to_paper(c, phase(n, 338, 359), 0xE7EAF0)
