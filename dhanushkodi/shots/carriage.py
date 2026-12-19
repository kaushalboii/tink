"""D04 (630–839): Inside Carriage No. 3 — swaying kerosene lamp & rain-streaked glass."""
from math import cos, pi, sin
import random

from xcm.engine import canvas as sk
from dhanushkodi.paint import (AMBER, INK, LANTERN, bloom, box, dot, fade, glow,
                               line, paint, phase, place, poly, rain_sheet, sky,
                               vignette, wash)


def draw(c, n: int):
    local = n - 630

    # Deep dark wooden interior surrounding two wide arched railway windows
    box(c, 0, 0, 1280, 540, 0x161110, 255)

    # Passing night storm seen through the two glowing train windows
    for win_x in (140, 700):
        c.save()
        clip = sk.Path()
        clip.value.addRoundedRect(sk.Rect.MakeXYWH(win_x, 96, 440, 286), 24, 24)
        c.clipPath(clip)

        # Dark slate coastal night sky & rushing sea horizon
        c.drawRect(sk.Rect.MakeXYWH(win_x, 96, 440, 286),
                   paint(wash((0, 96), (0, 382), 0x121928, 0x24334A, 0x151D2B, 0x0D111A, positions=(0.0, 0.56, 0.64, 1.0))))
        # Passing telegraph poles rushing backward outside the train
        for p_idx in range(3):
            px = win_x + 480 - ((local * 14 + p_idx * 190) % 580)
            line(c, px, 118, px, 382, 5.0, 0x0B0D12, 235)
            line(c, px - 18, 156, px + 18, 156, 2.5, 0x0B0D12, 230)
        # Sagging overhead wire rushing past
        line(c, win_x, 162, win_x + 440, 156 + sin(local * 0.1) * 4, 1.2, 0x0C1018, 180)
        # Distant sea horizon shimmer & first raindrops sliding diagonally across glass
        line(c, win_x, 282, win_x + 440, 282, 1.2, 0x5B768C, 90)
        rain_sheet(c, local, 55, -0.35, 11.0, 19.0, 0xDAE7F4, a_max=115, seed=401 + win_x)

        # Subtle raindrops clinging & sliding sideways on the window glass
        rng = random.Random(422 + win_x)
        for _ in range(24):
            dx = (rng.uniform(0, 440) - local * rng.uniform(0.8, 2.4)) % 440 + win_x
            dy = (rng.uniform(0, 286) + local * rng.uniform(0.3, 1.0)) % 286 + 96
            dot(c, dx, dy, rng.uniform(1.8, 3.6), rng.uniform(1.4, 2.6), 0xE7F1FA, rng.uniform(60, 145))

        # Quiet warm organic silhouettes of a mother & child inside the rain-flecked glass
        glow(c, win_x + 220, 236, 150, AMBER, 34)
        if win_x == 140:
            # Mother with softly draped sari shoulder & tied hair bun looking out to sea
            mom = (
                sk.Path()
                .moveTo(win_x + 48, 388)
                .cubicTo(win_x + 54, 336, win_x + 68, 298, win_x + 98, 286)
                .cubicTo(win_x + 94, 272, win_x + 92, 248, win_x + 114, 240)
                .cubicTo(win_x + 132, 234, win_x + 142, 250, win_x + 140, 268)
                .cubicTo(win_x + 138, 280, win_x + 134, 286, win_x + 128, 290)
                .cubicTo(win_x + 158, 304, win_x + 174, 338, win_x + 182, 388)
                .close()
            )
            c.drawPath(mom, paint(0x100C0B, 222))
            dot(c, win_x + 92, 260, 11, 10, 0x100C0B, 222)  # kondai bun
            # Subtle warm amber rim catching profile
            rim = sk.Path().moveTo(win_x + 134, 248).cubicTo(win_x + 144, 262, win_x + 140, 278, win_x + 132, 290)
            c.drawPath(rim, paint(0xE8A852, 85, 1.5))
        else:
            # Child resting chin lightly near window frame watching the storm
            kid = (
                sk.Path()
                .moveTo(win_x + 266, 388)
                .cubicTo(win_x + 270, 344, win_x + 284, 316, win_x + 306, 308)
                .cubicTo(win_x + 298, 296, win_x + 298, 274, win_x + 318, 268)
                .cubicTo(win_x + 336, 264, win_x + 344, 280, win_x + 340, 298)
                .cubicTo(win_x + 338, 304, win_x + 334, 308, win_x + 332, 310)
                .cubicTo(win_x + 356, 322, win_x + 368, 352, win_x + 374, 388)
                .close()
            )
            c.drawPath(kid, paint(0x100C0B, 218))
            rim = sk.Path().moveTo(win_x + 302, 276).cubicTo(win_x + 296, 290, win_x + 300, 302, win_x + 308, 310)
            c.drawPath(rim, paint(0xE8A852, 78, 1.4))
        c.restore()

        # Polished teak window frame & warm brass rim catchlight
        frame_p = sk.Path()
        frame_p.value.addRoundedRect(sk.Rect.MakeXYWH(win_x, 96, 440, 286), 24, 24)
        c.drawPath(frame_p, paint(0x3B2518, 245, 8.0))
        c.drawPath(frame_p, paint(0xB88242, 110, 1.4))

    # Central wooden carriage pillar between the two windows
    box(c, 588, 0, 104, 540, wash((588, 0), (692, 0), 0x140E0C, 0x2B1B14, 0x140E0C), 255)
    # Brass luggage rack silhouette running overhead
    line(c, 80, 62, 1200, 62, 3.0, 0x6F4E2B, 175)

    # Swaying warm brass kerosene lamp hanging right at center!
    sway_ang = sin(local * 0.085) * 9.5 + sin(local * 0.21) * 2.5
    with place(c, 640, 0, 1.0, angle=sway_ang):
        flick = 0.88 + 0.12 * sin(local * 0.43)
        line(c, 0, 0, 0, 108, 3.4, 0x1A130F, 250)
        # Wide radial warm golden illumination washing across the dark carriage
        glow(c, 0, 148, 340 * flick, 0xF5A842, 95 * flick)
        glow(c, 0, 142, 110 * flick, 0xFFE69E, 175 * flick)
        # Glass lantern globe & brass cap
        poly(c, [(-22, 112), (22, 112), (12, 96), (-12, 96)], 0x1A130F, 250)
        dot(c, 0, 142, 18, 24, 0xFFD984, 228 * flick)
        dot(c, 0, 140, 9, 13, 0xFFF7D4, 248)
        poly(c, [(-16, 166), (16, 166), (20, 176), (-20, 176)], 0x1A130F, 252)

    # Warm teak windowsill shelf below both windows
    box(c, 0, 388, 1280, 152, wash((0, 388), (0, 540), 0x261812, 0x120B09), 255)
    line(c, 0, 390, 1280, 390, 2.0, 0xB88242, 92)

    vignette(c, 0x080605, 115)
    fade(c, 1.0 - phase(n, 630, 654), 0x18171F)
    fade(c, phase(n, 818, 839), 0x1A2230)
