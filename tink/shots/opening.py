"""U01 (0–149): Opening palm-leaf folio with animated sikku kolam and brass lamp."""
from math import cos, pi, sin
import random

from tink.engine import canvas as sk
from tink.engine.brush import (GOLD, INK, KUMKUM, PAPER, VERMILION, bloom, box,
                               dot, ease, fade_to_paper, glow, key, line,
                               paint, phase, place, poly, sky, vignette, wash)


def _kolam_loop(c, cx, cy, r, petals, progress, rgb=PAPER, w=2.2, a=210, phase_off=0.0):
    """Draw a continuous woven lotus-kolam loop progressively from 0..1."""
    if progress <= 0.005:
        return
    steps = 160
    limit = max(2, int(steps * min(1.0, progress)))
    p = sk.Path()
    for i in range(limit + 1):
        t = (i / steps) * 2.0 * pi
        rad = r * (0.76 + 0.24 * cos(petals * t + phase_off))
        x = cx + rad * cos(t)
        y = cy + rad * sin(t)
        if i == 0:
            p.moveTo(x, y)
        else:
            p.lineTo(x, y)
    c.drawPath(p, paint(rgb, a, w, pressure=False))


def _vilakku(c, x, y, scale, n, alpha=1.0):
    """Minimal ink-silhouette Tamil brass oil lamp (kutthu vilakku) with warm flame."""
    with place(c, x, y, scale):
        # Base & fluted stem
        base = sk.Path().moveTo(-26, 56).cubicTo(-22, 42, -8, 38, -5, 22)
        base.lineTo(-4, -22).lineTo(-18, -32).cubicTo(-20, -39, -12, -41, 0, -40)
        base.cubicTo(12, -41, 20, -39, 18, -32).lineTo(4, -22).lineTo(5, 22)
        base.cubicTo(8, 38, 22, 42, 26, 56).close()
        c.drawPath(base, paint(INK, 240 * alpha))
        # Subtle brass rim gleam
        line(c, -16, -34, 16, -34, 2.0, GOLD, 175 * alpha)
        line(c, -19, 51, 19, 51, 1.8, GOLD, 110 * alpha)
        # Lamp bowl lip & wick tips
        dot(c, -18, -36, 3.2, 2.0, GOLD, 190 * alpha)
        dot(c, 18, -36, 3.2, 2.0, GOLD, 190 * alpha)
        # Flickering flame
        flick = 1.0 + 0.09 * sin(n * 0.37) + 0.05 * cos(n * 0.83)
        sway = 2.6 * sin(n * 0.23)
        glow(c, 0, -56, 86 * flick, 0xF5B546, 95 * alpha)
        glow(c, 0, -52, 40 * flick, 0xFFE292, 130 * alpha)
        outer = (
            sk.Path()
            .moveTo(0, -39)
            .cubicTo(-10, -48, -8, -62, sway, -76 * flick)
            .cubicTo(8, -62, 10, -48, 0, -39)
        )
        c.drawPath(outer, paint(0xEB8A2E, 235 * alpha))
        inner = (
            sk.Path()
            .moveTo(0, -41)
            .cubicTo(-5, -47, -4, -56, sway * 0.6, -65 * flick)
            .cubicTo(4, -56, 5, -47, 0, -41)
        )
        c.drawPath(inner, paint(0xFFF3C4, 245 * alpha))


def _seal(c, x, y, alpha):
    """Vermilion circular Tamil emblem stamp in the corner."""
    if alpha <= 0.01:
        return
    with place(c, x, y, 1.0):
        box(c, -21, -21, 42, 42, KUMKUM, 215 * alpha)
        c.drawRect(sk.Rect.MakeXYWH(-17, -17, 34, 34), paint(PAPER, 200 * alpha, 1.2, pressure=False))
        c.drawTextCentered("ஐ", 0, 1.5, sk.pick_tamil_font(), 20, 0xFFF7EFE0, alpha=alpha, shadow_argb=0)


def draw(c, n: int):
    # Warm palm-leaf / parchment backdrop with subtle radial lamp warmth
    sky(c, 0xEFE2C8, 0xF5EBDA, 0xE6D3B3, positions=(0.0, 0.52, 1.0))

    # Subtle olai chuvadi horizontal rules & margin ink threads
    rule_a = phase(n, 0, 28) * 58
    line(c, 58, 36, 1222, 36, 1.1, 0x7A5E3F, rule_a)
    line(c, 58, 42, 1222, 42, 0.6, 0x7A5E3F, rule_a * 0.7)
    line(c, 58, 498, 1222, 498, 1.1, 0x7A5E3F, rule_a)
    line(c, 58, 504, 1222, 504, 0.6, 0x7A5E3F, rule_a * 0.7)

    # Soft sepia ink-wash blooms framing the corners
    bloom(c, 165, 110, 120, 0xB89F7D, 11, a=34)
    bloom(c, 1120, 430, 140, 0xB09370, 17, a=38)

    # Faint dot matrix (pulli) for the kolam around center
    cx, cy = 640, 250
    dot_a = phase(n, 4, 32) * (1.0 - 0.35 * phase(n, 95, 130))
    if dot_a > 0.01:
        for gx in range(-2, 3):
            for gy in range(-2, 3):
                if abs(gx) + abs(gy) <= 3:
                    dot(c, cx + gx * 36, cy + gy * 36, 2.2, 2.2, 0x8F7252, 115 * dot_a)

    # Animated woven kolam drawn progressively by phase
    rot = (n - 20) * 0.0022
    glow(c, cx, cy, 240, 0xE9CFA0, 62 * phase(n, 8, 50))
    _kolam_loop(c, cx, cy, 116, 8, phase(n, 8, 66), rgb=0x4D3624, w=2.8, a=185, phase_off=rot)
    _kolam_loop(c, cx, cy, 116, 8, phase(n, 16, 74), rgb=0x9B402C, w=1.7, a=145, phase_off=rot + pi / 8)
    _kolam_loop(c, cx, cy, 168, 12, phase(n, 28, 92), rgb=0x5D432C, w=1.6, a=120, phase_off=-rot * 0.7)

    # Five small tinai pigment beads settling along the bottom arc
    tinai_colors = (0xC83E2B, 0x5B4B9E, 0x4E7A4A, 0x1D5C63, 0xC98A3E)
    for i, col in enumerate(tinai_colors):
        appear = phase(n, 60 + i * 7, 80 + i * 7)
        if appear > 0.01:
            bx = 640 + (i - 2) * 34
            by = 446 + (1.0 - appear) * 8
            dot(c, bx, by, 5.2 * appear, 5.2 * appear, col, 225 * appear)
            dot(c, bx, by, 8.2 * appear, 8.2 * appear, col, 85 * appear, w=0.8, pressure=False)

    # Subtle flanking kutthu vilakku lamps framing the title folio
    lamp_a = phase(n, 22, 58)
    if lamp_a > 0.01:
        _vilakku(c, 275, 315 + (1 - lamp_a) * 10, 0.72, n, lamp_a * 0.78)
        _vilakku(c, 1005, 315 + (1 - lamp_a) * 10, 0.72, n + 11, lamp_a * 0.78)

    # Main title: Tamil & English
    title_a = phase(n, 36, 76)
    if title_a > 0.01:
        drift = (1.0 - ease(phase(n, 36, 82))) * 10
        c.drawTextCentered(
            "ஐந்திணை", cx, 228 + drift, sk.pick_tamil_font(), 68,
            0xFF1F1612, alpha=title_a, shadow_argb=0x55E9D6B6, shadow_offset=2.0,
        )
        c.drawTextCentered(
            "AINTINAI", cx, 306 + drift * 0.6, sk.pick_latin_font(), 22,
            0xFF6B2D20, alpha=title_a * 0.92, tracking=8.5, shadow_argb=0,
        )
        c.drawTextCentered(
            "THE FIVE SANGAM LANDSCAPES", cx, 336 + drift * 0.4, sk.pick_latin_font(), 11.5,
            0xFF4D3B2C, alpha=title_a * 0.85, tracking=4.2, shadow_argb=0,
        )

    # Corner vermilion stamp
    _seal(c, 1170, 96, phase(n, 68, 98))

    # Drifting incense / dust motes caught in the lamp light
    rng = random.Random(301)
    for _ in range(22):
        bx = rng.uniform(120, 1160)
        by = rng.uniform(70, 470)
        spd = rng.uniform(0.18, 0.48)
        px = bx + sin(n * 0.025 + bx * 0.01) * 18
        py = (by - n * spd) % 420 + 60
        dot(c, px, py, rng.uniform(0.9, 2.1), rng.uniform(0.9, 2.1), GOLD, 65 * phase(n, 10, 40))

    vignette(c, 0x3D2A18, strength=72)
    # Soft fade in from warm paper and fade out into Neydal dusk
    fade_to_paper(c, 1.0 - phase(n, 0, 22), PAPER)
    fade_to_paper(c, phase(n, 130, 149), 0xF3E6CE)
