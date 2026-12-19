"""U06 (990–1199): Palai (பாலை) — arid ochre heat haze, dry split-hair brush, wind."""
from math import cos, pi, sin
import random

from tink.engine import canvas as sk
from tink.engine.brush import (INK, OCHRE, PAPER, bloom, box, dot, dry_ribbon,
                               ease, fade_to_paper, glow, key, line, mist_band,
                               paint, phase, place, poly, ridge, sky, twig,
                               vignette, wash)


def _thorn_tree(c, x, y, scale, local):
    """Gnarled arid acacia / thorn tree with seamless connected ink branches."""
    with place(c, x, y, scale):
        # Solid grounded gnarled trunk tapering upward
        trunk = (
            sk.Path()
            .moveTo(-16, 16)
            .cubicTo(-10, -24, -18, -68, -9, -118)
            .quadTo(-6, -140, -1, -152)
            .lineTo(7, -148)
            .cubicTo(4, -112, 16, -66, 11, -24)
            .lineTo(18, 16)
            .close()
        )
        c.drawPath(trunk, paint(0x1E140E, 248))
        # Subtle dry-brush ochre edge highlight along sunlit side
        rim = sk.Path().moveTo(10, -10).cubicTo(14, -56, 3, -104, 6, -146)
        c.drawPath(rim, paint(0xA87240, 115, 1.8, pressure=False))

        # Seamlessly connected primary & secondary gnarled boughs
        boughs = (
            ("0 -142 / -28 -164 -68 -182 / -112 -196 -166 -188", 8.0),
            ("-46 -172 / -78 -196 -124 -208", 4.2),
            ("-96 -186 / -128 -168 -154 -158", 3.0),
            ("2 -136 / 38 -162 84 -174 / 128 -182 174 -166", 7.6),
            ("64 -166 / 96 -196 142 -204", 3.8),
            ("112 -174 / 138 -152 162 -144", 2.8),
            ("-4 -98 / -44 -108 -96 -116", 5.2),
            ("-54 -109 / -82 -128 -108 -134", 2.6),
            ("4 -88 / 46 -104 94 -112", 4.8),
            ("48 -103 / 74 -124 98 -130", 2.4),
        )
        for spec, w in boughs:
            p = sk.Path()
            segs = [list(map(float, v.split())) for v in spec.split("/")]
            p.moveTo(*segs[0])
            for seg in segs[1:]:
                p.quadTo(*seg)
            c.drawPath(p, paint(0x211610, 244, w, pressure=True, dry=False))

        # Wind-torn sparse foliage clusters clinging to branch tips
        rng = random.Random(625)
        for _ in range(38):
            side = -1 if rng.random() < 0.5 else 1
            fx = side * rng.uniform(56, 178)
            fy = rng.uniform(-208, -142) if abs(fx) > 88 else rng.uniform(-142, -108)
            dx = 9 + sin(local * 0.1 + fx * 0.04) * 3.5
            line(c, fx, fy, fx + dx, fy + rng.uniform(-2.5, 2.0), rng.uniform(1.0, 2.2), 0x3D2A19, rng.uniform(95, 185))


def _kite(c, x, y, s, flap):
    wy = sin(flap) * 6.5 * s
    p = (
        sk.Path()
        .moveTo(x - 18 * s, y - 2 * s + wy)
        .quadTo(x - 6 * s, y - 7 * s, x, y)
        .quadTo(x + 6 * s, y - 7 * s, x + 18 * s, y - 2 * s + wy)
    )
    c.drawPath(p, paint(0x281B12, 200, max(1.0, 1.8 * s), pressure=False))


def draw(c, n: int):
    local = n - 990
    t = local / 210.0

    # Scorched ochre, pale bone & burnt sienna noon sky
    sky(
        c,
        0xF2DEC0,
        0xE9C389,
        0xD89A58,
        0xBA7138,
        positions=(0.0, 0.40, 0.72, 1.0),
    )

    # Blazing sun shimmering behind dry haze
    sun_x = 890 - t * 18
    sun_y = 148
    glow(c, sun_x, sun_y, 260, 0xFFF2C8, 128)
    glow(c, sun_x, sun_y, 120, 0xFFE8A4, 155)
    dot(c, sun_x, sun_y, 42, 42, 0xFFF7DC, 232)

    # Subtle mirage / heat-haze shimmering horizontal bands above dunes
    for i in range(6):
        hy = 278 + i * 16 + sin(local * 0.14 + i * 1.1) * 2.5
        mist_band(c, 640 + sin(local * 0.04 + i) * 60, hy, 1180, 12, 0xF7DFB0, 640 + i, a=34)

    # Distant eroded sandstone hills & sweeping dune ridges with dry brush edges
    ridge(c, 312, 44, 601, 0xA96F3F, a=185, freq=0.0042, haze_rgb=0xE4BD85)
    ridge(c, 356, 36, 602, 0x7A4929, a=225, freq=0.0056, haze_rgb=0xC2824A)

    # Cracked parched foreground earth
    earth_grad = wash((0, 385), (0, 540), 0xB8743A, 0x7D4623, 0x3D2315, positions=(0.0, 0.45, 1.0))
    box(c, 0, 386, 1280, 160, earth_grad, 255)
    # Dry-brush earth strata & fissures
    for i, (y0, amp, seed) in enumerate(((402, 6, 651), (428, 10, 652), (464, 14, 653), (496, 10, 654))):
        pts = [(x, y0 + sin(x * 0.009 + seed) * amp) for x in range(-20, 1320, 48)]
        dry_ribbon(c, pts, 14 - i * 1.5, 0x2F1B10, seed, a=150 - i * 15, strands=5)

    # Sharp sun-baked cracks fanning across the dry earth
    rng = random.Random(660)
    for _ in range(14):
        cx = rng.uniform(80, 1200)
        cy = rng.uniform(416, 512)
        p = sk.Path().moveTo(cx, cy)
        for _ in range(4):
            cx += rng.uniform(-44, 44)
            cy += rng.uniform(4, 22)
            p.lineTo(cx, cy)
        c.drawPath(p, paint(0x28170E, rng.uniform(100, 165), rng.uniform(0.9, 1.8), pressure=False))

    # Gnarled dead acacia tree anchored on the left ridge
    _thorn_tree(c, 285, 420, 1.08, local)

    # Wind-carved layered sandstone crag silhouette on the right
    crag = (
        sk.Path()
        .moveTo(942, 448)
        .cubicTo(958, 424, 982, 412, 1004, 396)
        .cubicTo(1028, 378, 1068, 366, 1102, 376)
        .cubicTo(1136, 386, 1172, 398, 1196, 418)
        .cubicTo(1214, 432, 1228, 442, 1244, 448)
        .close()
    )
    c.drawPath(crag, paint(0x2B1B11, 244))
    dry_ribbon(c, [(982, 410), (1035, 376), (1106, 380), (1182, 412)], 10, 0xC88A4B, 671, a=138, strands=5)
    dry_ribbon(c, [(968, 432), (1048, 420), (1140, 426)], 7, 0x5E381D, 672, a=155, strands=4)

    # Sweeping flying-white wind ribbons rushing left-to-right across Palai
    for i in range(6):
        wy = 190 + i * 52
        offset = (local * (6.2 + i * 0.9) + i * 230) % 1800 - 420
        pts = [
            (offset + j * 42, wy + sin(j * 0.55 + i + local * 0.05) * (10 + i * 2.5))
            for j in range(14)
        ]
        col = 0xF5E3C2 if i % 2 == 0 else 0xC98D4F
        dry_ribbon(c, pts, 18 + (i % 3) * 6, col, 680 + i, a=110 - i * 8, strands=5)

    # Blowing sand grains drifting fast in the noon wind
    rng_s = random.Random(699)
    for _ in range(42):
        px = (rng_s.uniform(0, 1280) + local * rng_s.uniform(4.5, 9.0)) % 1360 - 40
        py = rng_s.uniform(160, 520) + sin(local * 0.08 + px * 0.02) * 8
        dot(c, px, py, rng_s.uniform(1.2, 2.8), rng_s.uniform(0.8, 1.5), 0xF7E4C4, rng_s.uniform(85, 165))

    # Distant circling eagles / kites in the high heat
    for cx, cy, r, ph, s in ((730, 145, 76, 0.0, 0.85), (815, 122, 62, 2.4, 0.62)):
        kx = cx + cos(local * 0.032 + ph) * r
        ky = cy + sin(local * 0.032 + ph) * r * 0.34
        _kite(c, kx, ky, s, local * 0.08 + ph)

    vignette(c, 0x2E1A0D, strength=88)
    fade_to_paper(c, 1.0 - phase(n, 990, 1014), 0xEFDBBA)
    fade_to_paper(c, phase(n, 1178, 1199), PAPER)
