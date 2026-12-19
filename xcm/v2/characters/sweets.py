"""The tuft, the little pigtail and the sugar skewer in the courtyard."""
from math import cos, radians, sin

from xcm.engine.brush import ease, key, place
from .figure import SKIN, _candy, sweet_contact
from .strokes import K, W, bloom, hair, mark, oval, shape, wash


def _cheek(c, x, y):
    with place(c, x, y):
        c.scale(1, .73)
        bloom(c, 0, 0, 23, 0xE8987B, 103)
        for j in range(3):
            mark(c, f"{-5+5*j} 1 L{-3+5*j} -5", 0xD68B7B, .9, 136)


def _tuft(c, n):
    """The leading child looks over a shoulder, then balks at the second child."""
    start = n < 1730
    beat = sin(.24*n)
    shape(c, "-34 36 Q-77 65 -55 154 Q-2 168 69 149 Q83 67 29 39",
          wash(-54, 57, 52, 151, 0x797278, 0x4A424A), 2)
    shape(c, "-25 35 Q-22 60 8 80 L23 36", SKIN, 2)
    mark(c, "-38 39 Q-24 77 15 102 L28 39 L15 39 L6 78 Q-18 57 -21 39")
    with place(c, -35, 54, 1, 8*beat if start else -34):
        shape(c, "4 -5 Q-35 1 -57 -9 L-78 -23 Q-86 -24 -80 -16 L-70 -7 "
              "L-90 -15 Q-100 -14 -91 -8 L-73 1 L-94 -3 Q-101 1 -93 4 L-73 9 "
              "Q-90 9 -85 16 L-56 21 Q-22 44 4 23", SKIN, 1.5)
        hair(c, (-51, 23, -35, 30, -20, 35, 2, 24), K, 4, 2)
    with place(c, 41, 51, 1, 5*beat if start else 24):
        shape(c, "-4 -4 C47 -20 94 16 89 33 Q89 48 74 44 Q65 47 58 40 "
              "L48 33 Q15 21 -1 29", SKIN, 1.5)
        mark(c, "88 30 Q83 24 78 25 M86 36 L76 31 M80 41 L72 37", K, 1.4)
        hair(c, (25, -9, 60, -8, 89, 14, 89, 34), K, 4, 2)
    with place(c, 0, 0, 1, -19+4*beat if start else -4-3*beat):
        shape(c, "-51 12 C-62 -61 10 -77 39 -42 Q56 -27 53 14 "
              "C73 7 64 38 46 33 Q15 68 -39 39 Q-66 40 -65 21 Q-63 8 -51 12",
              wash(0, -26, 0, 56, W, SKIN, 0xF9E6DE), 1.4)
        hair(c, (-51, 9, -57, -33, -40, -41, -29, -48), K, 4, 2)
        hair(c, (-44, 39, -18, 58, 32, 62, 49, 28), K, 3, 1)
        mark(c, "-13 -37 Q-24 -64 -2 -63 Q22 -59 11 -32 Q6 -26 20 -24 "
             "Q-6 -23 -13 -37", wash(1, -60, 7, -33, 0x615962, K))
        hair(c, (-11, -44, -14, -63, 7, -68, 10, -52), K, 3, 2)
        for j in (-1, 1):
            with place(c, 4+20*j, 7, 1, j*3):
                hair(c, (-8, 4, -8, -12, 4, -15, 9, -4), K, 3.8, 1)
                oval(c, 4, -1, 3.8, 5.5, K)
                oval(c, 2, -3, .95, 1.4, W)
            _cheek(c, 34*j, 24)
        hair(c, (5, 9, 6, 13, 13, 13, 7, 16), K, 1.7)
        if start:
            shape(c, "-4 23 L14 21 Q14 42 4 41 Q-5 40 -4 23", 0xA45857, 1.5)
            mark(c, "-3 24 L12 22 Q8 31 -2 29", W)
            oval(c, 5, 36, 5, 3, 0xF09D91)
        else:
            shape(c, "-7 33 Q1 13 12 30 Q13 40 -7 33Z", 0xECA99E, 1.8)
            mark(c, "-4 29 Q2 18 10 29 Q1 26 -4 29", W)


def _fringe(c, part, profile=False):
    """Vary the parting, brush pressure and length as the skull turns."""
    mark(c, "-53 -11 C-42 -75 41 -70 56 -15 Q1 -36 -53 -11",
         wash(0, -56, 0, -18, K, 0xC7BFC4, W))
    for j, tip in enumerate((-53, -44, -33, -21, -10, 10, 23, 34, 45, 55)):
        u = tip - part
        end = -32+.0056*tip**2 + 3*sin(j*5)
        if profile and 3 <= j <= 5:
            end -= 6
        hair(c, (tip, end, tip-u*.04-6, -44+.005*tip**2, part+.53*u, -56, part, -54),
             K, 6+sin(j*2), 2)
        hair(c, (part, -54, part+.49*u, -55, tip-u*.12-4, -43, tip-1, end),
             W, 1.5, 1, 103)
    hair(c, (-53, -14, -42, -68, 34, -69, 54, -16), K, 2.8, 2)


def _pigtail(c, n, profile=False, back=False):
    swing = sin(n*.28)
    with place(c, -18 if profile or back else 35, 31, 1, 8*swing, profile or back):
        hair(c, (1, -2, 9, 10, 34, 15, 45, 4+4*swing), K, 3.2, 1)
        oval(c, 45, 4+4*swing, 3, 2.3, K)
    if profile:
        shape(c, "-19 49 C-66 31 -64 -23 -27 -46 Q-9 -61 28 -46 "
              "C48 -36 49 -21 50 -1 Q51 6 60 8 L55 14 Q58 36 47 43 Q26 49 16 47",
              wash(0, -21, 0, 52, W, SKIN), 1.4)
        hair(c, (-19, 49, -65, 33, -67, -17, -27, -47), K, 3, 2)
        hair(c, (14, 49, 55, 49, 55, 43, 56, 26), K, 2.9, 2)
        _cheek(c, 27, 23)
        hair(c, (22, -2, 26, -11, 37, -18, 47, -15), K, 2.8)
        with place(c, 39, 6):
            blink = key(n, (1758, 0), (1760, .94), (1762, 0))
            c.scale(1, 1-blink)
            mark(c, "-9 5 Q-4 -6 4 -7 Q-3 -2 -9 5")
            oval(c, 1, -1, 3.1, 5.6, K)
            oval(c, 2, -4, .9, 1.2, W)
        hair(c, (42, 19, 43, 23, 54, 24, 54, 23), K, 1.8)
        shape(c, "-6 17 C-23 -1 -23 36 0 34", SKIN, 1.7)
        hair(c, (-13, 21, -13, 16, -10, 17, -8, 22), K, 2)
    elif back:
        shape(c, "-47 23 C-76 -54 24 -89 50 -21 Q71 58 13 54 Q-32 52 -47 23",
              wash(0, -17, 3, 54, W, SKIN), 1.4)
        hair(c, (33, 16, 54, 7, 49, 42, 33, 44), K, 2.9, 2)
        hair(c, (-13, 28, -15, 43, -37, 39, -49, 18), K, 1.8, 1)
        hair(c, (28, 52, 58, 47, 59, 36, 55, 9), K, 2, 1)
    else:
        shape(c, "-50 3 C-59 -50 -12 -63 22 -49 C43 -42 56 -19 48 8 "
              "C65 7 57 34 37 34 Q-5 70 -39 39 Q-50 34 -50 3Z",
              wash(0, -36, 2, 53, W, SKIN, 0xF5E4DE), 1.45)
        hair(c, (-48, 12, -50, 32, -40, 47, -14, 50), K, 3.1, 2)
        hair(c, (39, 16, 50, 6, 52, 18, 46, 21), K, 2)
        for j, x in enumerate((-34, 6)):
            with place(c, x, 8):
                hair(c, (-10, -15, -4, -20, 8, -20, 13, -9), K, 1.9)
                mark(c, "-9 4 Q-4 -6 9 3 Q-2 2 -9 6")
                hair(c, (-8, 5, -1, -2, 3, 2, 10, 3), K, 2)
            _cheek(c, x-4+19*j, 27)
        shape(c, "-28 28 L-8 25 Q-12 51 -28 28", 0xAA5452, 1.3)
        mark(c, "-27 29 L-10 26 Q-16 38 -27 29", W)
    _fringe(c, -17 if profile or back else -4, profile)


def _gown(c, back=False):
    cloth = wash(-40, 62, 24, 177, 0xE8E4E3, 0xC7C4C4, 0xABA7AB)
    shape(c, "-52 92 Q-63 128 -44 146 L-76 244 L46 249 L74 195 L49 144 "
          "Q54 98 37 62 Q12 38 -22 48 Q-47 51 -52 92",
          cloth, 1.8)
    hair(c, (-39, 56, -30, 44, 26, 39, 43, 67), K, 5, 2)
    hair(c, (-31, 88, -40, 133, -23, 147, -44, 161), K, 2, 2, 134)
    hair(c, (42, 145, 32, 142, -23, 148, -34, 135), K, 3, 1, 179)
    shape(c, "-47 145 Q7 158 50 142 L48 154 Q8 166 -49 155Z", W, 2)
    hair(c, (-46, 145, -12, 148, 41, 151, 51, 139), K, 5, 2)
    if not back:
        shape(c, "-20 30 Q-9 48 -17 62 Q9 105 24 55 Q13 54 18 27",
              wash(0, 35, 0, 71, 0xA59599, W), 1.6)
        hair(c, (-19, 50, -22, 82, 13, 93, 23, 52), W, 7, 1, 217)


def _carry(c, n, run):
    with place(c, 0, 0, 1, -14 if run else -3):
        cloth = wash(-44, 61, -66, 125, 0xE6E1DF, 0xC0BCBC)
        if run:
            shape(c, "21 47 C56 41 120 72 115 110 Q104 150 44 129 "
                  "L31 103 L30 80", cloth, 2.3)
            hair(c, (25, 46, 71, 37, 151, 111, 88, 132), K, 5.7, 2)
            shape(c, "42 89 Q30 86 41 101 Q56 115 80 110", SKIN, 1.4)
            hair(c, (48, 71, 58, 46, 80, 59, 89, 76), K, 2.3, 1, 139)
        else:
            shape(c, "19 48 Q53 43 79 129 L126 230 L59 237 Q24 128 9 75",
                  cloth, 1.65)
            hair(c, (14, 47, 34, 38, 57, 63, 71, 107), K, 5, 2)
        _gown(c)
        if run:
            shape(c, "58 105 Q48 85 38 86 Q26 87 26 98 Q17 101 23 106 "
                  "Q25 118 37 111 L53 115", SKIN, 1.6)
            mark(c, "25 98 L33 94 M23 106 L35 100", K, 1.2)
        lift = key(n, (1730, -3), (1744, 2)) if run else key(n, (1745, 1), (1763, -7), (1769, 11))
        with place(c, -36, 72, 1, lift):
            if run:
                shape(c, "18 -16 Q-11 -7 -77 -53 Q-71 -26 -100 -16 "
                      "Q-76 16 -3 32 L13 39", cloth, 1.2)
                hair(c, (-96, -12, -83, 11, -47, 24, 9, 35), K, 3, 2)
                x, y = -97, -61
            else:
                shape(c, "4 -11 Q-9 -7 -33 30 L-51 15 Q-35 53 -62 65 "
                      "Q-46 114 0 71 Q20 44 14 32", cloth, 1.4)
                hair(c, (-60, 64, -38, 125, 18, 59, 9, 27), K, 4, 2)
                x, y = -67, 19
            hair(c, (x+16, y-1, x+31, y+17, x+21, y+42, x+3, y+48), K, 4.2, 2)
            with place(c, x, y, 1.11, -14-lift):
                _candy(c, 1785)
                shape(c, "19 17 Q14 9 13 0 Q14 -11 8 -12 Q4 -13 0 -15 "
                      "C-3 -17 -5 -15 -3 -12 L1 -9 L-10 -12 C-16 -14 -18 -9 -12 -6 "
                      "Q-18 -4 -13 0 Q-15 5 -9 7 Q-10 12 -3 13 Q2 13 4 19 L6 26 "
                      "Q14 26 19 17", wash(13,24,-7,-13,0xEACFC9,SKIN,W), 1.37)
                hair(c, (-12,-6,-8,-6,-2,-5,2,-3),K,1.55)
                hair(c, (-13,0,-10,-1,-6,0,0,3),K,1.37)
                hair(c, (-9,7,-6,6,-3,8,1,8),K,1.29)
                hair(c, (5,-6,6,-1,9,3,12,5),0xB89088,1.04)
                hair(c, (4,26,21,23,20,17,16,14),K,2.65,2)
        with place(c, -9 if run else 0, 0, 1, 14 if run else -7+sin(.34*n)*2):
            _pigtail(c, n, profile=not run)


def _exit(c, n):
    with place(c, 0, 0, 1, -18+1.7*sin(n*.26)):
        shape(c, "-38 83 Q-69 96 -133 225 L-65 235 Q-15 157 1 80", 0xC4C1C4, 1.6)
        _gown(c)
        shape(c, "46 146 Q79 130 103 180 Q62 154 47 155 L91 195 "
              "Q76 201 41 151", W, 1.8)
        with place(c, 32, 64, 1, 6*sin(n*.29)):
            shape(c, "-3 -10 C34 -8 101 65 63 93 Q17 118 -6 67 "
                  "Q14 71 16 58 C4 35 -6 27 -11 42", wash(37, 12, 6, 96, 0xDFDDDC, 0xA49EA1), 1.5)
            hair(c, (66, 45, 97, 99, 32, 118, -5, 69), K, 5, 2)
            hair(c, (-1, 37, 26, 28, 46, 47, 58, 66), K, 2, 1, 133)
            shape(c, "15 57 Q0 23 -17 25 Q-33 27 -30 35 Q-37 40 -33 43 "
                  "Q-35 49 -28 50 Q-24 59 -19 51 Q-12 55 0 55 L10 64Z", SKIN, 1.7)
            mark(c, "-31 36 L-19 32 M-33 43 L-23 39 M-27 50 L-21 46", K, 1.4)
        with place(c, -4, 0, 1, 10):
            _pigtail(c, n)


def _reach(n):
    """Elbow arc in the child's local field. Both hands meet at the grip."""
    rock = -4+5*sin(n*.27)
    bend = key(n, (1769, -47), (1775, -57), (1785, -43), (1787, -32))
    length = key(n, (1769, 113), (1776, 124), (1785, 84), (1787, 77))
    a = radians(bend)
    return rock, 42+length*cos(a)+14*sin(a), 72+length*sin(a)-14*cos(a)


def _pass(c, n):
    rock, u, v = _reach(n)
    with place(c, 0, 0, 1, rock):
        with place(c, -16, -13, 1, 6):
            shape(c, "-32 47 Q-58 44 -130 238 L-48 237 L-14 117",
                  wash(-45, 49, -70, 163, 0xC8C3C6, 0xE7E4E1), 1.4)
            _gown(c, back=True)
            with place(c, 9, -7, 1, -1+sin(n*.19)):
                _pigtail(c, n, back=True)
        cloth = wash(21, 46, 26, 94, 0xDFDBD9, 0xBCB9BA, 0xCAC7C7)
        shape(c, f"6 39 Q{u-34} 60 {u-10} {v+8} Q{u+1} {v+9} {u+7} {v+24} "
              f"Q{u+12} 94 {u-38} 94 Q{u-61} 96 -1 110", cloth, 1.35)
        hair(c, (2, 38, 48, 46, u-28, 51, u-10, v+8), K, 3.8, 2)
        hair(c, (-6, 90, 42, 82, 56, 18, u-43, 62), K, 2, 2, 165)
        hair(c, (u-20, 66, u-29, 54, u-24, 49, u-12, 19+v), K, 2, 1, 167)
        with place(c, u, v, 1, -rock):
            if n < 1785:
                with place(c, 0, 0, 1, key(n, (1770, 1), (1777, -3), (1785, 0))):
                    _candy(c, 1785)
                shape(c, "-13 10 Q-17 4 -12 -1 Q-13 -6 -8 -8 Q-7 -13 -2 -12 "
                      "L4 -9 Q10 -19 13 -13 Q17 -6 13 3 L6 21",
                      wash(-9,15,9,-13,0xE6CDC5,SKIN,W),1.39)
                hair(c,(8,-14,2,-2,-3,-1,-7,-3),K,1.74,1)
                mark(c,"-9 -8 Q-4 -8 0 -5 M-12 -2 Q-10 1 -5 1 M-14 4 L-9 6",K,1.13)
                hair(c,(13,-11,16,-3,13,6,7,13),K,1.69,1)
            else:
                release = ease((n-1785)/2)
                shape(c, "-14 10 Q-19 -1 -14 -7 Q-11 -10 -10 -4 L-8 1 "
                      f"Q-4 {6+3*release} 2 {6+2*release} L8 {1-5*release} "
                      f"Q11 {-3-3*release} 12 1 Q17 -2 15 4 L12 11 Q10 17 4 23",
                      wash(-10,14,13,-5,0xE5C7BE,SKIN,W),1.32)
                hair(c,(11,0,10,3,9,5,4,10),K,1.28)
                hair(c,(12,8,11,11,9,13,4,14),K,1.2)
                hair(c,(-8,1,-9,7,-6,10,-5,12),K,1.12)
            hair(c, (-15, 9, -8, 5, 4, 12, 6, 24), K, 4.7, 2)


def child(c, x, y, scale, n, pose, bun=False):
    with place(c, x, y, scale):
        if bun:
            _tuft(c, n)
        elif pose in ('give', 'empty'):
            _pass(c, n)
        elif pose == 'run':
            _exit(c, n)
        else:
            _carry(c, n, pose == 'lead')


def children(c, n, draw_child):
    """Hold the main actions while the camera tracks the right-to-left dash."""
    if n < 1730:
        draw_child(c, 1006-3.5*(n-1719), 450-5*sin(.36*n), 1, n, 'run', True)
    elif n < 1745:
        draw_child(c, 211-1.7*(n-1730), 463-3*sin(.39*n), .97, n, 'run', True)
        draw_child(c, 440-1.5*(n-1730), 380-4*sin(.32*n), 1.03, n, 'lead')
    elif n < 1769:
        draw_child(c, 377+.74*(n-1745), 351+3*sin(.24*n), 1.02, n, 'carry')
    elif n < 1788:
        rock, u, v = _reach(n)
        a = radians(rock)
        size = .939
        hx, hy = sweet_contact(1785)
        transfer = ease((n-1779)/5)
        x = key(n, (1769, 456), (1774, 487), (1781, 490))
        y = key(n, (1769, 383), (1775, 367), (1781, 369))
        x += (hx-size*(u*cos(a)-v*sin(a))-x)*transfer
        y += (hy-size*(u*sin(a)+v*cos(a))-y)*transfer
        draw_child(c, x, y, size, n, 'give' if n < 1785 else 'empty')
    else:
        draw_child(c, 289-.91*(n-1788), 371+4*sin(.22*n), .99, n, 'run')
