"""D10 (1860–1979): Minimal sumi-e memorial card on bare rice paper."""
from xcm.engine import canvas as sk
from dhanushkodi.paint import (INK, PAPER, TURQ, VERMILION, box, dot, fade,
                               glow, ink_bank, line, paint, phase, place,
                               rice_paper, serif_font, spray, tamil_font,
                               text_center, vignette)


def draw(c, n: int):
    local = n - 1860
    rice_paper(c, PAPER, 0x9DB0B4, 38, seed=1)
    ink_bank(c, 220, 430, 520, 220, 0xB8C2C4, 2, a=34)
    ink_bank(c, 1060, 120, 480, 220, 0xC6BEB4, 3, a=32)

    a_line = phase(local, 0, 28) * 62
    line(c, 64, 42, 1216, 42, 1.0, 0x5E564E, a_line, pressure=False)
    line(c, 64, 498, 1216, 498, 1.0, 0x5E564E, a_line, pressure=False)

    # Brushed railway rails converging into a single turquoise horizon drop
    ra = phase(local, 8, 52)
    if ra > 0.01:
        for i in range(9):
            u = i / 8
            y = 192 - u * 44
            hw = 58 - u * 46
            line(c, 640 - hw, y, 640 + hw, y, 2.2 - u * 1.4, INK, ra * (150 - u * 90), pressure=False)
        line(c, 582, 194, 636, 146, 2.4, INK, ra * 195, pressure=True)
        line(c, 698, 194, 644, 146, 2.4, INK, ra * 195, pressure=True)
        glow(c, 640, 144, 26, TURQ, 110 * ra)
        dot(c, 640, 144, 4.0, 4.0, TURQ, 240 * ra)

    ta = phase(local, 24, 62)
    if ta > 0.01:
        text_center(c, "தனுஷ்கோடி", 640, 274, tamil_font(), 54, INK, a=ta)
        text_center(c, "IN MEMORY OF THE 1964 RAMESWARAM CYCLONE", 640, 336, serif_font(), 12.0, 0x9C261F, a=ta * 0.92, tracking=3.8)
        text_center(c, "December 22–23, 1964  ·  Pamban–Dhanushkodi Passenger #653", 640, 366, serif_font(), 10.6, 0x4A423A, a=ta * 0.84, tracking=1.8)
        text_center(c, "10 chapters painted & scored procedurally in Python", 640, 404, serif_font(), 9.8, 0x615850, a=ta * 0.74, tracking=1.5)

    sa = phase(local, 36, 68)
    if sa > 0.01:
        with place(c, 1170, 96, 1.0):
            box(c, -22, -22, 44, 44, VERMILION, 230 * sa)
            c.drawRect(sk.Rect.MakeXYWH(-17, -17, 34, 34), paint(PAPER, 215 * sa, 1.2, pressure=False))
            text_center(c, "த", 0, 1, tamil_font(), 19, PAPER, a=sa)

    spray(c, 999, 640, 270, 460, 160, 32, 2.2, 0x35312E, 52)
    vignette(c, 0x2F2A26, 44)
    fade(c, 1.0 - phase(n, 1860, 1882), PAPER)
    fade(c, phase(n, 1954, 1979), 0x100E12)
