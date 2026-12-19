"""U07 (1200–1349): Closing colophon uniting all five Sangam tinais."""
from math import cos, pi, sin

from tink.engine import canvas as sk
from tink.engine.brush import (GOLD, INK, KUMKUM, PAPER, bloom, box, dot, ease,
                               fade_to_paper, glow, line, paint, phase, place,
                               sky, vignette)
from .opening import _kolam_loop, _seal, _vilakku


def draw(c, n: int):
    local = n - 1200
    sky(c, 0xEFE1C6, 0xF6ECD9, 0xE8D4B4, positions=(0.0, 0.5, 1.0))

    line(c, 58, 36, 1222, 36, 1.1, 0x7A5E3F, 52)
    line(c, 58, 498, 1222, 498, 1.1, 0x7A5E3F, 52)
    bloom(c, 640, 240, 165, 0xDDC296, 701, a=34)

    cx, cy = 640, 224
    # Five landscape pigment emblems converging gently into a balanced ring
    tinai_meta = (
        ("நெய்தல்", 0xC83E2B),
        ("குறிஞ்சி", 0x5B4B9E),
        ("மருதம்", 0x4E7A4A),
        ("முல்லை", 0x1D5C63),
        ("பாலை", 0xC98A3E),
    )
    ring_p = ease(phase(local, 6, 62))
    radius = 128 - (1.0 - ring_p) * 34
    _kolam_loop(c, cx, cy, 88, 5, phase(local, 8, 68), rgb=0x73563B, w=1.7, a=145, phase_off=local * 0.004)

    for i, (label, col) in enumerate(tinai_meta):
        ang = -pi / 2 + i * (2 * pi / 5) + local * 0.003
        bx = cx + cos(ang) * radius
        by = cy + sin(ang) * radius * 0.86
        a = phase(local, 10 + i * 6, 36 + i * 6)
        dot(c, bx, by, 7.2, 7.2, col, 220 * a)
        dot(c, bx, by, 11.2, 11.2, col, 82 * a, w=0.9, pressure=False)
        c.drawTextCentered(
            label, bx, by + (28 if i == 0 else 23), sk.pick_tamil_font(), 10.5,
            0xFF3E2D20, alpha=a * 0.86, shadow_argb=0,
        )

    # Quiet glowing kutthu vilakku in the heart of the ring
    _vilakku(c, cx, cy + 4, 0.78, n, phase(local, 4, 34))

    # Closing Tamil proverb-inspired line & English credits
    ta_a = phase(local, 36, 72)
    if ta_a > 0.01:
        c.drawTextCentered(
            "யாதும் ஊரே யாவரும் கேளிர்", cx, 392, sk.pick_tamil_font(), 24,
            0xFF1F1612, alpha=ta_a, shadow_argb=0x55EAD7B8, shadow_offset=1.4,
        )
        c.drawTextCentered(
            "EVERY TOWN IS OURS · ALL PEOPLE ARE KIN", cx, 428, sk.pick_latin_font(), 11.0,
            0xFF6B3224, alpha=ta_a * 0.90, tracking=3.5, shadow_argb=0,
        )
        c.drawTextCentered(
            "Kaniyan Pungundranar · Purananuru 192  ·  Tink v1  ·  Synthesized in Python",
            cx, 456, sk.pick_latin_font(), 9.2,
            0xFF5A4534, alpha=ta_a * 0.78, tracking=1.6, shadow_argb=0,
        )

    _seal(c, 1170, 96, phase(local, 48, 76))
    vignette(c, 0x3D2A18, strength=76)
    fade_to_paper(c, 1.0 - phase(n, 1200, 1222), PAPER)
    fade_to_paper(c, phase(n, 1326, 1349), 0x1A1513)
