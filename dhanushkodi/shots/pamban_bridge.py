"""D03 (390–629): Train #653 crossing the iconic Pamban Bridge at blue-hour dusk."""
from math import cos, pi, sin
import random

from xcm.engine import canvas as sk
from dhanushkodi.paint import (AMBER, INK, LANTERN, bloom, box, dot,
                               draw_steam_train, fade, glow, line, mist_band,
                               paint, phase, poly, sky, vignette, wash)


def _pamban_bridge(c, y_deck: float):
    """Long sweeping coastal cantilever bridge piers & steel lattice girders."""
    # Deck girder band
    box(c, -20, y_deck, 1320, 10, 0x111319, 252)
    box(c, -20, y_deck + 10, 1320, 4, 0x2B3040, 210)
    # Stone/concrete piers marching across the shimmering bay
    for px in range(40, 1280, 138):
        poly(c, [(px - 12, y_deck + 12), (px + 12, y_deck + 12), (px + 18, 412), (px - 18, 412)], 0x151822, 245)
        # Waterline foam collar around each pier base
        dot(c, px, 408, 28, 3.6, 0x8BA8BA, 120)
        # Steel underside truss diagonals
        if px < 1200:
            nxt = px + 138
            steps = 4
            for i in range(steps):
                x0 = px + (nxt - px) * (i / steps)
                x1 = px + (nxt - px) * ((i + 1) / steps)
                line(c, x0, y_deck + 10, (x0 + x1) * 0.5, y_deck + 26, 1.3, 0x181B25, 220)
                line(c, (x0 + x1) * 0.5, y_deck + 26, x1, y_deck + 10, 1.3, 0x181B25, 220)
            line(c, px, y_deck + 26, nxt, y_deck + 26, 1.2, 0x181B25, 210)

    # Raised central Scherzer rolling-lift truss frame silhouette
    bx0, bx1 = 560, 740
    top = y_deck - 56
    line(c, bx0, y_deck, bx0 + 26, top, 3.4, 0x101218, 248)
    line(c, bx1, y_deck, bx1 - 26, top, 3.4, 0x101218, 248)
    line(c, bx0 + 26, top, bx1 - 26, top, 3.4, 0x101218, 248)
    for k in range(3):
        xa = bx0 + 26 + k * 42
        line(c, xa, top, xa + 42, y_deck, 1.8, 0x101218, 235)
        line(c, xa, y_deck, xa + 42, top, 1.8, 0x101218, 235)


def draw(c, n: int):
    local = n - 390
    t = local / 240.0

    # Deep blue-hour indigo melting into lingering copper horizon glow
    sky(c, 0x1B2438, 0x2B3B56, 0x5A5A70, 0xB87354, 0x21293B, positions=(0.0, 0.36, 0.56, 0.72, 1.0))

    # Faint rising half-moon veiled behind thin coastal haze
    glow(c, 1020, 128, 120, 0xDCE8F4, 72)
    dot(c, 1020, 128, 26, 26, 0xEDF3FA, 215)
    mist_band(c, 980 - local * 0.2, 148, 360, 22, 0x2C3A52, 301, a=68)

    # Atmospheric rolling storm hints gathering far right
    bloom(c, 280 + local * 0.3, 130, 160, 0x202A3E, 311, a=85)
    bloom(c, 1140 - local * 0.22, 175, 190, 0x161D2E, 312, a=105)

    # Expansive shimmering strait beneath Pamban Bridge
    box(c, 0, 394, 1280, 160, wash((0, 394), (0, 540), 0x4E4652, 0x1F2C3D, 0x0D1420, positions=(0.0, 0.32, 1.0)), 255)
    # Soft rolling water ripples
    for k in range(14):
        wy = 412 + k * 9.5
        p = sk.Path()
        for i in range(45):
            wx = -20 + i * 30
            yy = wy + sin(wx * 0.015 + local * 0.045 + k) * (1.8 + k * 0.22)
            p.moveTo(wx, yy) if i == 0 else p.lineTo(wx, yy)
        c.drawPath(p, paint(0x0B1018 if k % 2 else 0x8BA6BA, 45 + k * 5 if k % 2 else 28, 1.1))

    y_deck = 304
    _pamban_bridge(c, y_deck)

    # Train #653 gliding steadily left-to-right across the Pamban Bridge!
    train_x = 180 + t * 760
    draw_steam_train(c, train_x, y_deck + 2, 1.05, local, headlight=0.88, wind=0.35, steam_heavy=1.05)

    # Warm amber reflections of every passenger carriage trailing down onto the dark bay
    for off in (-350, -240, -130, -10):
        rx = train_x + off
        fl = 0.8 + 0.2 * sin(local * 0.14 + off)
        for r in range(7):
            ry = 418 + r * 14
            line(c, rx - 18 + sin(local * 0.1 + r) * 6, ry, rx + 26 + sin(local * 0.1 + r) * 6, ry,
                 2.2, AMBER, (68 - r * 8) * fl)

    # Faint flickering red lantern beacon on bridge lift tower
    blink = 0.5 + 0.5 * sin(local * 0.18)
    glow(c, 650, y_deck - 60, 22, 0xFF4D3D, 110 * blink)
    dot(c, 650, y_deck - 60, 2.8, 2.8, 0xFF7B6B, 240 * blink)

    vignette(c, 0x090C14, 92)
    fade(c, 1.0 - phase(n, 390, 412), 0x20283B)
    fade(c, phase(n, 608, 629), 0x18171F)
