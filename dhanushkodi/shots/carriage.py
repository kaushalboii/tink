"""D04 (630–839): Sumi-e Carriage No. 3 — pale mist outside rain-streaked wood frames."""
from math import sin
import random

from xcm.engine import canvas as sk
from dhanushkodi.paint import (AMBER, INK, LANTERN, PAPER, box, dot, fade, glow,
                               ink_bank, line, loaded, paint, phase, place, poly,
                               rain_sheet, spray, sweep, vignette)


def draw(c, n: int):
    local = n - 630
    # Warm dark sumi-e timber interior wall
    box(c, 0, 0, 1280, 540, 0x181312, 255)
    ink_bank(c, 640, 270, 1280, 540, 0x3A2E26, 2, a=85)

    for win_x in (140, 700):
        c.save()
        clip = sk.Path()
        clip.value.addRoundedRect(sk.Rect.MakeXYWH(win_x, 96, 440, 286), 22, 22)
        c.clipPath(clip)

        # Stark pale rain-fogged rice paper outside — silhouettes read dramatically!
        c.drawRect(sk.Rect.MakeXYWH(win_x, 96, 440, 286), paint(0xDCDCD8, 255))
        ink_bank(c, win_x + 220, 150, 520, 180, 0x6A7280, 1 + (win_x // 500), a=95)
        sweep(c, (win_x - 20, 286, win_x + 140, 282, win_x + 300, 290, win_x + 460, 284), 22, 0x363E4A, 155, 402 + win_x)

        # Passing telegraph poles whipping past in raw black ink
        for p_idx in range(3):
            px = win_x + 480 - ((local * 14 + p_idx * 190) % 580)
            line(c, px, 118, px, 382, 5.2, INK, 240, pressure=True)
            line(c, px - 18, 156, px + 18, 156, 2.6, INK, 232, pressure=False)
        line(c, win_x, 162, win_x + 440, 156 + sin(local * 0.1) * 4, 1.3, INK, 175, pressure=False)

        # Crisp dark sumi-e rain streaks slanting over bright mist
        rain_sheet(c, local, 62, -0.38, 12.0, 20.0, 0x222834, a_max=120, seed=401 + win_x)
        spray(c, 422 + win_x, win_x + 220, 240, 180, 110, 32, 3.0, 0x1E222A, 65)

        # Expressive hand-brushed silhouettes of mother & child inside the bright window
        if win_x == 140:
            mom = (
                sk.Path().moveTo(win_x + 46, 388)
                .cubicTo(win_x + 54, 336, win_x + 68, 298, win_x + 98, 286)
                .cubicTo(win_x + 94, 272, win_x + 92, 248, win_x + 114, 240)
                .cubicTo(win_x + 132, 234, win_x + 142, 250, win_x + 140, 268)
                .cubicTo(win_x + 138, 280, win_x + 134, 286, win_x + 128, 290)
                .cubicTo(win_x + 158, 304, win_x + 174, 338, win_x + 182, 388).close()
            )
            c.drawPath(mom, paint(INK, 248))
            c.drawPath(mom, paint(INK, 255, 3.8, pressure=True))
            dot(c, win_x + 92, 260, 11, 10, INK, 248)
            line(c, win_x + 136, 250, win_x + 134, 286, 1.8, AMBER, 130, pressure=False)
        else:
            kid = (
                sk.Path().moveTo(win_x + 266, 388)
                .cubicTo(win_x + 270, 344, win_x + 284, 316, win_x + 306, 308)
                .cubicTo(win_x + 298, 296, win_x + 298, 274, win_x + 318, 268)
                .cubicTo(win_x + 336, 264, win_x + 344, 280, win_x + 340, 298)
                .cubicTo(win_x + 338, 304, win_x + 334, 308, win_x + 332, 310)
                .cubicTo(win_x + 356, 322, win_x + 368, 352, win_x + 374, 388).close()
            )
            c.drawPath(kid, paint(INK, 246))
            c.drawPath(kid, paint(INK, 255, 3.4, pressure=True))
            line(c, win_x + 300, 276, win_x + 306, 308, 1.6, AMBER, 120, pressure=False)
        c.restore()

        fp = sk.Path()
        fp.value.addRoundedRect(sk.Rect.MakeXYWH(win_x, 96, 440, 286), 22, 22)
        c.drawPath(fp, paint(0x332118, 248, 8.0, pressure=False))
        c.drawPath(fp, paint(0xC68C48, 120, 1.4, pressure=False))

    # Overhead rack & swaying warm kerosene lamp
    loaded(c, [(80, 62, 2.2), (640, 62, 2.5), (1200, 62, 2.2)], 0x6F4E2B, 175, 451, dry=4)
    sway_ang = sin(local * 0.085) * 9.5 + sin(local * 0.21) * 2.5
    with place(c, 640, 0, 1.0, angle=sway_ang):
        flick = 0.88 + 0.12 * sin(local * 0.43)
        line(c, 0, 0, 0, 108, 3.4, INK, 250, pressure=False)
        glow(c, 0, 148, 340 * flick, AMBER, 95 * flick)
        glow(c, 0, 142, 110 * flick, 0xFFE69E, 185 * flick)
        poly(c, [(-22, 112), (22, 112), (12, 96), (-12, 96)], INK, 250)
        dot(c, 0, 142, 18, 24, LANTERN, 232 * flick)
        dot(c, 0, 140, 9, 13, 0xFFF7D4, 248)
        poly(c, [(-16, 166), (16, 166), (20, 176), (-20, 176)], INK, 252)

    vignette(c, 0x090707, 96)
    fade(c, 1.0 - phase(n, 630, 654), 0xDFDBD5)
    fade(c, phase(n, 818, 839), 0xE2DFDA)
