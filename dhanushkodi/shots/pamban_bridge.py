"""D03 (390–629): Train #653 crossing Pamban Bridge painted in bold sumi-e on pale mist paper."""
from math import sin

from dhanushkodi.paint import (AMBER, INK, PAPER, VERMILION, box, dot,
                               draw_steam_train, fade, glow, ink_bank, line,
                               loaded, paint, phase, poly, rice_paper, spray,
                               sweep, vignette)


def _pamban_bridge(c, y_deck: float):
    # Main bridge deck brushed with oblique nib + dry edge
    loaded(c, [(-20, y_deck + 4, 5.2), (420, y_deck + 4, 5.6), (860, y_deck + 4, 5.2), (1300, y_deck + 4, 5.4)],
           INK, 245, 301, dry=7)
    for px in range(40, 1280, 138):
        poly(c, [(px - 11, y_deck + 10), (px + 11, y_deck + 10), (px + 17, 412), (px - 17, 412)], INK, 232, w=3.4)
        sweep(c, (px - 32, 412, px - 10, 408, px + 12, 414, px + 34, 410), 6, 0x7A848E, 105, 310 + px)
        if px < 1200:
            nxt = px + 138
            for i in range(4):
                x0 = px + (nxt - px) * (i / 4)
                x1 = px + (nxt - px) * ((i + 1) / 4)
                line(c, x0, y_deck + 8, (x0 + x1) * 0.5, y_deck + 26, 1.5, INK, 200, pressure=False)
                line(c, (x0 + x1) * 0.5, y_deck + 26, x1, y_deck + 8, 1.5, INK, 200, pressure=False)
            line(c, px, y_deck + 26, nxt, y_deck + 26, 1.3, INK, 185, pressure=False)
    # Iconic Scherzer rolling-lift steel truss in crisp calligraphy
    bx0, bx1, top = 560, 740, y_deck - 56
    line(c, bx0, y_deck, bx0 + 26, top, 3.8, INK, 248)
    line(c, bx1, y_deck, bx1 - 26, top, 3.8, INK, 248)
    line(c, bx0 + 26, top, bx1 - 26, top, 3.8, INK, 248)
    for k in range(3):
        xa = bx0 + 26 + k * 42
        line(c, xa, top, xa + 42, y_deck, 1.8, INK, 225, pressure=False)
        line(c, xa, y_deck, xa + 42, top, 1.8, INK, 225, pressure=False)


def draw(c, n: int):
    local = n - 390
    t = local / 240.0

    # Pale blue-grey rice paper negative space — unmistakable sumi-e print aesthetic!
    rice_paper(c, 0xECEAE6, 0x8F98A6, 78, seed=3)

    # Ink-cloud mist banks sweeping dramatically across upper paper
    ink_bank(c, 260 + local * 0.35, 118, 620, 175, 0x525A6A, 3, a=86)
    ink_bank(c, 1080 - local * 0.25, 152, 680, 190, 0x3D4454, 4, a=96)

    # Minimal pale ink-ring moon floating cleanly on bare rice paper
    glow(c, 1020, 128, 92, PAPER, 125)
    dot(c, 1020, 128, 28, 28, 0xFBF9F4, 245)
    dot(c, 1020, 128, 28, 28, 0x3A3F4A, 95, w=1.6, pressure=True)

    # Brushed wet-grey strait ripples beneath the bridge
    for k in range(8):
        wy = 414 + k * 18
        sweep(c, (-40, wy, 380 + sin(local * 0.05 + k) * 40, wy + 4, 880, wy - 4, 1320, wy + 2),
              11 + k * 2.5, 0x262E3C if k % 2 else 0x5E6878, 86 + k * 10, 340 + k)

    y_deck = 304
    _pamban_bridge(c, y_deck)

    train_x = 180 + t * 760
    draw_steam_train(c, train_x, y_deck + 2, 1.06, local, headlight=0.92, wind=0.38, steam_heavy=1.18)

    # Warm amber carriage reflections brushed softly into the water below
    for off in (-350, -240, -130, -10):
        rx = train_x + off
        for r in range(6):
            ry = 422 + r * 16
            line(c, rx - 16 + sin(local * 0.1 + r) * 5, ry, rx + 24 + sin(local * 0.1 + r) * 5, ry,
                 2.2, AMBER, 92 - r * 12, pressure=False)

    # Tiny vermilion warning lamp atop the Scherzer lift frame
    blink = 0.55 + 0.45 * sin(local * 0.18)
    glow(c, 650, y_deck - 60, 26, VERMILION, 135 * blink)
    dot(c, 650, y_deck - 60, 3.2, 3.2, VERMILION, 250 * blink)

    spray(c, 399, 640, 260, 520, 180, 48, 2.6, 0x1E1C22, 62)
    vignette(c, 0x23252C, 54)
    fade(c, 1.0 - phase(n, 390, 412), 0xEAE6E0)
    fade(c, phase(n, 608, 629), 0xDFDBD5)
