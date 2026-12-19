"""D10 (1860–1979): Minimal coastal memorial colophon remembering December 22, 1964."""
from math import cos, pi, sin

from xcm.engine import canvas as sk
from dhanushkodi.paint import (CRIMSON, INK, PAPER, TURQ, bloom, box, dot, ease,
                               fade, glow, line, paint, phase, place,
                               serif_font, sky, tamil_font, text_center, vignette)


def draw(c, n: int):
    local = n - 1860
    sky(c, 0xECE1CB, 0xF5ECD9, 0xE4D7BE, positions=(0.0, 0.52, 1.0))
    bloom(c, 640, 250, 210, 0x9BBBC2, 991, a=28)

    # Fine archival borders
    a_line = phase(local, 0, 28) * 62
    line(c, 64, 42, 1216, 42, 1.0, 0x5E5142, a_line)
    line(c, 64, 498, 1216, 498, 1.0, 0x5E5142, a_line)

    # Minimal railway track converging silently into a calm turquoise horizon dot
    ra = phase(local, 8, 52)
    if ra > 0.01:
        for i in range(9):
            u = i / 8
            y = 192 - u * 44
            hw = 58 - u * 46
            line(c, 640 - hw, y, 640 + hw, y, 2.2 - u * 1.4, 0x4A3C30, ra * (150 - u * 90))
        line(c, 582, 194, 636, 146, 2.0, 0x3D3229, ra * 175)
        line(c, 698, 194, 644, 146, 2.0, 0x3D3229, ra * 175)
        glow(c, 640, 144, 24, TURQ, 95 * ra)
        dot(c, 640, 144, 3.8, 3.8, TURQ, 225 * ra)

    ta = phase(local, 24, 62)
    if ta > 0.01:
        text_center(c, "தனுஷ்கோடி", 640, 274, tamil_font(), 52, 0x1D1714, a=ta, shadow=0x44EAD7B8, shadow_y=1.8)
        text_center(c, "IN MEMORY OF THE 1964 RAMESWARAM CYCLONE", 640, 336, serif_font(), 12.0, 0x7A241E, a=ta * 0.9, tracking=3.8, shadow=0)
        text_center(c, "December 22–23, 1964  ·  Pamban–Dhanushkodi Passenger #653", 640, 366, serif_font(), 10.6, 0x4E3F31, a=ta * 0.82, tracking=1.8, shadow=0)
        text_center(c, "10 chapters painted & scored procedurally in Python", 640, 404, serif_font(), 9.8, 0x615244, a=ta * 0.72, tracking=1.5, shadow=0)

    sa = phase(local, 36, 68)
    if sa > 0.01:
        with place(c, 1170, 96, 1.0):
            box(c, -21, -21, 42, 42, CRIMSON, 215 * sa)
            c.drawRect(sk.Rect.MakeXYWH(-17, -17, 34, 34), paint(PAPER, 200 * sa, 1.2))
            text_center(c, "த", 0, 1, tamil_font(), 19, PAPER, a=sa, shadow=0)

    vignette(c, 0x2F2920, 68)
    fade(c, 1.0 - phase(n, 1860, 1882), PAPER)
    fade(c, phase(n, 1954, 1979), 0x0C1016)
