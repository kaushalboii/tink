"""D07 (1290–1499): Iconic Hokusai-meets-Tamil-ink curling tidal wave towering above #653."""
from math import cos, pi, sin
import random

from xcm.engine import canvas as sk
from dhanushkodi.paint import (AMBER, FOAM, INK, bloom, box, dot,
                               draw_steam_train, dry_sweep, ease, fade, glow,
                               line, paint, phase, place, poly, rain_sheet, sky,
                               vignette, wash)


def _great_wave(c, rise: float, local: int):
    """Colossal curling ink-black tidal wave arching over the train."""
    crest_x = 890 - rise * 260
    crest_y = 335 - rise * 265
    # Deep indigo-black body curling dramatically from right to left
    wave = (
        sk.Path()
        .moveTo(1320, 560)
        .lineTo(1320, 120)
        .cubicTo(1160, 48 - rise * 30, 960, 18 + (1 - rise) * 180, crest_x - 30, crest_y)
        .cubicTo(crest_x - 115, crest_y + 22, crest_x - 125, crest_y + 98, crest_x - 52, crest_y + 128)
        .cubicTo(crest_x + 28, crest_y + 148, 860 - rise * 140, 290, 740 - rise * 120, 392)
        .cubicTo(540, 420, 280, 425, -40, 438)
        .lineTo(-40, 560)
        .close()
    )
    w_grad = wash(
        (crest_x, crest_y), (1180, 520),
        0x1A3B4C, 0x0F2533, 0x070E16,
        positions=(0.0, 0.45, 1.0),
    )
    c.drawPath(wave, paint(w_grad, 255))

    # Sweeping inner white-ink striation lines expressing raw swirling force
    for s in range(7):
        off = s * 22
        sp = (
            sk.Path()
            .moveTo(1310, 190 + off * 1.4)
            .cubicTo(1110, 120 + off, 940 - rise * 80, 82 + off + (1 - rise) * 160, crest_x - 15 + off * 0.4, crest_y + 38 + off * 0.9)
        )
        c.drawPath(sp, paint(0x7FA8BC if s % 2 else FOAM, 96 - s * 10, 2.2 - s * 0.16))

    # Iconic claw-like Hokusai ink-brush curling foam tongues (no round bubble dots!)
    rng = random.Random(711)
    glow(c, crest_x - 42, crest_y + 38, 130 * (0.5 + 0.5 * rise), FOAM, 78)
    for i in range(18):
        u = i / 17
        ang = u * pi * 1.18 + 0.25
        base_x = crest_x + cos(ang) * 42 * (0.55 + 0.45 * rise)
        base_y = crest_y + 34 - sin(ang) * 38 * (0.55 + 0.45 * rise)
        reach = rng.uniform(36, 78) * (0.5 + 0.5 * rise)
        tip_x = base_x - cos(ang - 0.55) * reach - 24
        tip_y = base_y + sin(ang - 0.55) * reach * 0.45 + 14
        mx = (base_x + tip_x) * 0.5 - 12
        my = (base_y + tip_y) * 0.5 - 18
        tongue = (
            sk.Path()
            .moveTo(base_x + 12, base_y + 12)
            .quadTo(mx + 8, my - 8, tip_x, tip_y)
            .quadTo(mx - 6, my + 8, base_x - 10, base_y - 4)
            .close()
        )
        c.drawPath(tongue, paint(FOAM if i % 2 else 0xD3E6EE, rng.uniform(165, 238)))
    # Crisp dark ink outline clawing across the white crest
    for i in range(6):
        ang = 0.5 + i * 0.34
        x0 = crest_x + cos(ang) * 38
        y0 = crest_y + 26 - sin(ang) * 28
        line(c, x0, y0, x0 - 44, y0 + 28, 1.4, 0x1A3B4C, 120)
    # Fine flying sea-spray mist specks
    for i in range(52):
        spread = (local * 2.4 + i * 11) % 160
        sx = crest_x - 62 - spread * rng.uniform(0.6, 1.5)
        sy = crest_y + 22 + (spread ** 1.22) * 0.25 + rng.uniform(-34, 28)
        dot(c, sx, sy, rng.uniform(1.0, 2.8), rng.uniform(0.9, 2.2), FOAM, rng.uniform(100, 220))


def draw(c, n: int):
    local = n - 1290
    t = local / 210.0

    # Pale stark storm-break sky magnifying the ink silhouette of the rising wave
    sky(c, 0x202D3D, 0x4E657A, 0x9BB0BC, 0xD2DDE2, positions=(0.0, 0.35, 0.72, 1.0))

    # Distant storm cloud wash
    bloom(c, 220, 110, 210, 0x1A2534, 701, a=110, squash=0.6)
    bloom(c, 640, 82, 230, 0x283648, 702, a=85, squash=0.55)

    # Fragile silhouette of Train #653 holding its warm golden headlight against the giant wave!
    train_x = 340 + sin(local * 0.05) * 14
    draw_steam_train(c, train_x, 428, 0.94, local, headlight=1.1, wind=1.0, steam_heavy=1.0)

    # Colossal curling wave rising smoothly from t=0 to apex t=0.82, then plunging into white foam!
    rise = ease(min(1.0, t / 0.72))
    _great_wave(c, rise, local)

    # Heavy diagonal spray & storm rain
    rain_sheet(c, local, 185, -0.5, 16, 26, FOAM, a_max=98, seed=744)

    # Final overwhelming white-foam wash swallowing the frame into silence (D08)
    crash = phase(local, 148, 209)
    if crash > 0.01:
        for i in range(6):
            dry_sweep(c, [(1300 - j * 110, 60 + i * 86) for j in range(14)], 110, FOAM, 760 + i, a=180 * crash, strands=5)
        fade(c, crash, 0xE7EFF2)

    vignette(c, 0x070B10, 96 * (1.0 - crash * 0.6))
    fade(c, 1.0 - phase(n, 1290, 1308), 0x101824)
