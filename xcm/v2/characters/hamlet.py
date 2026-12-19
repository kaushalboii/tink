"""Neighbours and children on the three paths reflected in the pupil."""
from math import cos, radians, sin

from xcm.engine.brush import key, place
from .strokes import K, W, bloom, hair, mark, oval, shape, wash

COAL = 0x312D35
SLATE = 0x5D565F
ROSE = 0xD97E92
PEARL = 0xE4DDE0
ASH = 0x948B90
FACE = 0xFFF7F2


def _pails(c, n, side):
    """Suspend the load below the yoke. The front pail lags the rear."""
    swing = 3.7*sin(n*.16+side*.4)
    a = radians(swing)
    x, y = -114 if side < 0 else 133, 32 if side < 0 else 14
    # Each hand takes the rope partway down.
    drop = 72 if side < 0 else 43
    with place(c, x, y, 1, swing):
        mark(c, f"0 0 L0 {drop} L-17 119 M0 {drop} L18 121", COAL, 2.1)
        shape(c, "-24 117 L-19 166 Q2 177 21 166 L26 114Z",
              wash(-21, 124, 21, 123, SLATE, PEARL, ASH, SLATE), 1.9)
        for j in (-2, -1, 0, 1, 2):
            hair(c, (9*j, 112, 8*j, 137, 8*j, 154, 8*j, 169), COAL, 1.2, 1)
        shape(c, "-28 113 Q-1 120 28 112 L27 122 Q0 132 -26 122Z", ASH, 1.6)
        oval(c, 0, 113, 26, 5, PEARL)
        oval(c, 0, 113, 26, 5, COAL, 255, 1.7)
        hair(c, (-22, 162, -10, 167, 9, 169, 21, 162), COAL, 1.8, 2)
    return x-drop*sin(a), y+drop*cos(a)


def _carrier(c, n):
    with place(c, 1269, 290):
        for i in (-1, 1):
            with place(c, 21+i*24, 149, 1, 0, i < 0):
                shape(c, "-26 0 Q-27 46 11 83 L49 80 Q30 46 42 -8Z",
                      wash(0, 8, 5, 88, ASH, W, W), 1.6)
                hair(c, (8, 82, 13, 83, 32, 87, 53, 79), K, 5, 2)
                hair(c, (40, 76, 23, 71, 19, 51, 6, 43), SLATE, 1.5, 1)
        strap = wash(-36, 3, 25, 67, SLATE, ASH, COAL)
        wrists = [_pails(c, n, i) for i in (-1, 1)]
        shape(c, "-118 35 C-71 12 26 -3 136 10 L140 17 C60 5 -41 14 -113 39Z", SLATE, 1.7)
        hair(c, (-115, 36, -64, 18, 24, 3, 130, 15), K, 2.1, 2)
        shape(c, "-31 70 C-68 97 -55 147 -41 183 Q27 189 89 181 "
              "Q91 111 43 57Z", wash(-53, 124, 84, 86, 0xB8B0B0, 0x91888C, SLATE), 1.2)
        hair(c, (-42, 180, -43, 164, -45, 131, -39, 112), COAL, 3.1, 1)
        hair(c, (14, 170, 35, 149, 42, 144, 46, 122), COAL, 1.8, 2)
        shape(c, "-15 15 L-49 36 Q-57 80 -34 85 L61 72 Q88 31 23 12Z",
              wash(0, 35, 12, 88, W, PEARL), 1.8)
        shape(c, "-47 72 Q17 84 57 62 L59 77 Q32 90 -42 84Z", strap, 2)
        shape(c, "-18 20 L19 63 L30 52 L-1 13 M31 18 Q23 43 -21 72 "
              "Q32 62 45 22Z M-47 50 Q-44 42 -14 20 L-31 20Z", strap, 1.5)
        hair(c, (-42, 85, 0, 89, 37, 89, 61, 76), K, 3.5, 2)
        hair(c, (-48, 77, -32, 34, -65, 140, -52, 164), COAL, 3.4, 2)
        hair(c, (43, 64, 78, 102, 86, 138, 88, 181), COAL, 3.6, 1)
        hair(c, (24, 88, 48, 118, 20, 126, -23, 171), W, 8, 2, 56)
        hair(c, (-40, 114, -38, 142, -21, 168, 1, 183), SLATE, 2.7, 2, 111)
        mark(c, "-40 71 Q-15 80 53 65 L0 78Z", PEARL, a=131)
        with place(c, 0, 0, 1, -14+1.7*sin(n*.21)):
            oval(c, 34, -13, 12, 14, K)
            shape(c, "-30 -12 Q-42 26 5 23 Q42 25 28 -14 L15 -36Z",
                  wash(0, -11, 0, 19, PEARL, FACE), 1.55)
            mark(c, "-30 3 Q-38 -57 22 -29 Q44 -14 25 11 Q13 -13 -3 -23 "
                 "Q-29 -17 -30 3")
            shape(c, "-31 -6 Q-31 -42 13 -34 Q32 -33 36 0 Q6 -36 -31 -6", ASH, 1.6)
            shape(c, "-8 -30 Q-21 -52 -30 -43 L-23 -24 L-8 -29 "
                  "Q14 -52 18 -30 L-3 -24Z", ASH, 1.5)
            oval(c, -8, -27, 5, 6, SLATE)
            for x in (-20, 2):
                mark(c, f"{x-7} -1 Q{x} -8 {x+10} -1 Q{x+2} 6 {x-7} -1", W, 1.1)
                hair(c, (x-7, 0, x-3, -6, x+5, -3, x+9, 0), K, 2.15, 2)
                oval(c, x-2, 0, 3, 3.6, K)
                oval(c, x-3, -1, .84, .84, W)
                hair(c, (x-6, -6, x-5, -10, x+5, -11, x+8, -8), K, 2, 2)
                bloom(c, x, 6, 8, ROSE, 50)
            hair(c, (-32, -6, -29, -33, -8, -34, 21, -31), W, 2, 2, 159)
            hair(c, (-17, 11, -12, 16, -5, 13, 0, 10), K, 1.6, 2)
        for side, (x, y) in zip((-1, 1), wrists):
            with place(c, 0, 0, 1, 0, side < 0):
                u, v = side*x, y
                sleeve = wash(39, 27, 59, 84, W, PEARL)
                shape(c, f"66 54 Q89 65 {u-9} {v-7} L{u-5} {v+9} "
                      f"Q66 {v+21} 46 60", W, 1.5)
                shape(c, "26 16 Q46 16 74 40 Q86 44 87 57 Q63 54 53 77 "
                      "Q35 72 37 53", sleeve, 1.8)
                hair(c, (49, 34, 57, 40, 59, 46, 52, 68), SLATE, 1.5, 1, 166)
                hair(c, (78, 46, 66, 44, 51, 62, 51, 72), K, 2.5, 2)
                with place(c, u, v, 1, 18 if side < 0 else -8):
                    shape(c, "-12 -5 L-3 -14 Q2 -17 1 -8 Q13 -6 8 2 Q9 13 -6 11 L-12 8",
                          FACE, 1.6)
                    mark(c, "-1 -3 L8 -2 M0 3 L7 3 M-4 8 L4 8", COAL, 1.4)


def _flower(c, n):
    """The tufted child from the courtyard catches up with the carrier."""
    with place(c, 1067, 417):
        shape(c, "1 61 Q14 88 38 93 L53 90 Q39 86 35 68Z",
              wash(21, 70, 44, 87, ASH, W), 1.2)
        hair(c, (38, 93, 43, 95, 50, 94, 57, 90), K, 3.4, 2)
        shape(c, "-17 57 L-18 85 L5 112 L25 109 L14 77 L39 72 L30 54Z", W, 1.55)
        hair(c, (3, 109, 16, 116, 24, 110, 34, 109), K, 4.4, 2)
        hair(c, (-14, 85, -11, 92, 4, 107, 14, 106), SLATE, 1.4, 2)
        shape(c, "-17 14 Q-50 26 -53 52 L-58 66 L-51 62 Q-46 66 -42 49 "
              "L-12 31", FACE, 1.55)
        rise = key(n, (2010, -3), (2029, 3), (2042, 0), (2081, -2))
        with place(c, 17, 19, 1, rise):
            shape(c, "-2 -6 Q15 -1 39 -19 L44 -9 Q20 16 -3 13", FACE, 1.6)
            with place(c, 44, -15, 1, 8+rise):
                mark(c, "4 -25 L-2 10", COAL, 1.65)
                for i in range(5):
                    with place(c, 4, -24, 1, 72*i):
                        shape(c, "-1 0 Q-7 -7 0 -8 Q6 -9 1 0Z", W, 1.15)
                oval(c, 4, -24, 2, 2, ROSE)
                shape(c, "-9 -2 Q-8 -13 -1 -8 Q8 -8 4 -1 Q4 8 -8 7", FACE, 1.2)
                mark(c, "-2 -5 L5 -4 M-2 -1 L5 0 M-4 3 L3 3", K, 1.2)
        shape(c, "-20 18 Q-43 56 -11 71 Q16 85 33 54 L20 15Z",
              wash(-24, 28, 22, 53, 0x867C81, COAL), 1.7)
        shape(c, "-7 16 L14 41 L19 15Z", W, 1.4)
        mark(c, "-13 20 Q0 48 13 63 L23 16 L18 15 L14 42 L-6 20Z")
        hair(c, (-22, 64, -4, 77, 19, 79, 35, 52), K, 5, 2)
        with place(c, 0, 0, 1, -15+sin(n*.2)):
            shape(c, "-25 -1 Q-28 -34 0 -33 Q23 -35 27 -5 Q39 -5 29 8 "
                  "Q10 25 -14 14 Q-40 15 -25 -1", FACE, 1.45)
            oval(c, -6, -33, 10, 9, K)
            hair(c, (-11, -38, -4, -48, 3, -37, 1, -31), W, 2.6, 2, 127)
            for x in (-4, 16):
                hair(c, (x-5, 0, x-3, -10, x+3, -7, x+4, -3), K, 2.7, 1)
                oval(c, x+1, -3, 1.9, 2.6, K)
            bloom(c, -17, 5, 8, ROSE, 65)
            hair(c, (-25, -1, -30, -14, -17, -30, -11, -31), K, 2.2, 2)
            shape(c, "2 4 L11 4 Q6 15 2 4Z", W, 1.4)


def _chase(c, n):
    with place(c, 309, 369):
        shape(c, "-21 53 Q-29 78 -49 72 L-50 79 Q-27 89 -9 68 "
              "M-2 62 L4 95 L24 91 L15 62", W, 1.6)
        hair(c, (-50, 78, -57, 80, -48, 59, -62, 71), K, 3, 2)
        hair(c, (6, 95, 9, 98, 24, 95, 26, 90), K, 2.1, 2)
        shape(c, "-29 43 Q-47 70 -10 71 Q14 89 26 55Z", SLATE, 1.7)
        shape(c, "-14 9 Q-39 15 -29 51 L-46 61 L12 69 L24 56 L11 21Z",
              wash(-33, 21, 20, 57, PEARL, ASH), 1.5)
        hair(c, (-34, 43, -36, 53, -41, 54, -46, 61), COAL, 2.8, 2)
        shape(c, "-31 35 Q-3 32 17 43 L22 50 Q0 39 -34 42", COAL, 1.15)
        for i in (-1, 1):
            with place(c, i*12, 11, 1, 0, i < 0):
                shape(c, "-4 8 Q29 16 22 -18 Q12 -26 11 -16 L11 -4 L-8 -7", FACE, 1.35)
                mark(c, "18 -18 L16 -11 M22 -13 L20 -9", K, 1.1)
        with place(c, 0, -4, 1, -5+2*sin(n*.22)):
            oval(c, 0, 0, 23, 20, COAL)
            for i in (-1, 1):
                hair(c, (14*i, -12, 18*i, -13, 20*i, -16, 23*i, -18), K, 3.5, 2)
                oval(c, i*23, -18, 5, 5, K)
                hair(c, (0, -4, 4*i, -9, i*10, -15, i*22, -18), W, 2.5, 1, 159)
                hair(c, (-18, 1+i*4, -10, 10+i*3, 12, 7+i*3, 22, -2+i*2), W, 2, 2, 134)
            for i in range(13):
                x = -25+i*4
                oval(c, x, -13+.01*x*x, 3.4, 4+sin(i), ROSE, 211)
                oval(c, x, -15+.01*x*x, 1.8, 1.4, W, 183)
    with place(c, 438, 340):
        shape(c, "-23 69 L-33 103 L-74 97 L-77 102 Q-39 115 -18 104 L-5 77 "
              "L5 125 L16 124 L12 96 L1 81", PEARL, 1.6)
        mark(c, "-74 98 L-81 96 L-80 117 L-74 110Z M4 124 Q24 117 29 119 Q21 128 4 128")
        shape(c, "-24 65 L-50 99 L-29 107 Q-14 104 -9 85 L-1 114 L14 111 "
              "Q12 87 -1 70", SLATE, 1.5)
        shape(c, "-14 12 Q-55 24 -43 57 L-53 77 Q-34 97 0 89 L-3 35 Q33 41 55 22 "
              "L47 12 Q31 21 -14 12", wash(-23, 12, 7, 76, ASH, 0xAAA4A5, 0x867D83), 1.55)
        shape(c, "-37 61 Q-20 64 -2 58 L-1 65 L-38 68Z", W, 1.2)
        shape(c, "-35 25 Q-67 27 -42 58 L-24 47 L-38 32", ASH, 1.3)
        hair(c, (-34, 29, -29, 36, -26, 47, -17, 49), K, 1.9, 1)
        shape(c, "-38 50 L-27 41 Q-18 44 -19 54 L-25 54 L-31 58Z", FACE, 1)
        mark(c, "-27 44 L-25 48 M-24 43 L-22 47", COAL, .9)
        hair(c, (-23, 68, -11, 70, -6, 70, 0, 75), K, 2.3, 2)
        shape(c, "48 22 Q49 10 55 8 L65 3 Q70 3 63 10 Q67 17 54 22", W, 1.3)
        mark(c, "55 12 L63 10 M57 16 L64 15", K, 1.1)
        with place(c, 0, 0, 1, 4+2*sin(n*.26)):
            shape(c, "-21 -2 Q-26 -26 2 -29 Q28 -29 21 -2 Q26 6 14 9 "
                  "Q-4 22 -9 22 L-8 16 Q-26 13 -21 -2", FACE, 1.6)
            for j in range(-4, 5):
                hair(c, (j*5, -15+.61*j*j, j*5-1, -26, j*4, -30, 1, -29), K, 3, 2)
            for x in (-15, 2):
                hair(c, (x-4, -3, x, -7, x+3, -5, x+5, -3), K, 1.8, 2)
                oval(c, x, -1, 1.7, 2.3, K)
            bloom(c, 9, 5, 8, ROSE, 67)
            hair(c, (-22, -4, -21, -32, 8, -35, 19, -14), K, 2.2, 2)
            shape(c, "-11 6 L-2 5 Q-4 14 -11 6", W, 1.1)
            hair(c, (-17, 5, -21, 13, -36, 11, -39, 6), K, 1.5, 2)


def _gatherers(c, n):
    # Two grown-ups greet the proud boy balancing a load between them.
    with place(c, 147, 285):
        shape(c, "-13 26 L-10 61 L-7 64 L-2 63 L-1 35Z", ASH, 1.2)
        mark(c, "-10 63 L1 63", K, 1.9)
        shape(c, "-20 23 Q-33 50 -21 63 L-10 64 Q-15 38 -6 33 L-3 33 L-5 24Z", ASH, 1)
        hair(c, (-23, 62, -22, 67, -11, 66, -7, 64), K, 2.4)
        shape(c, "-8 -3 Q-35 0 -24 29 L-5 34 L4 24 L-6 16 L1 6", PEARL, 1)
        shape(c, "-4 10 Q-3 27 10 28 L8 21 L2 7 M4 1 Q14 18 18 1 L22 0 "
              "Q21 27 4 19 L-4 10", W, 1)
        with place(c, 0, 0, 1, 4*sin(n*.2)):
            shape(c, "-6 -8 L12 -10 L15 4 L4 9 L4 18 L-2 11 L-9 1Z", FACE, 1)
            shape(c, "-22 -6 L-9 -14 L-4 -20 L5 -17 L22 -12 L12 -8Z", 0xD2BDA7, 1)
            mark(c, "3 -4 L9 -3 M9 2 L14 -1 M8 4 L15 6", K, 1)
            oval(c, 7, -2, 1, 1, K)
            hair(c, (4, 7, 1, 19, -1, 14, 6, 22), W, 3.2)
        with place(c, -23, 22, 1, 1.9*sin(.17*n)):
            mark(c, "-14 -11 L42 36 L32 47", K, 1.9)
            hair(c, (44, 33, 40, 38, 33, 39, 32, 47), K, 2.2)
        oval(c, -22, 24, 4, 4, FACE)
        mark(c, "-26 24 L-20 25 M-26 21 L-20 22 M-24 10 Q-21 16 -11 17", COAL, .9)
    with place(c, 205, 301):
        for j in (-1, 1):
            with place(c, 7*j, 25, 1, -17*j, j < 0):
                shape(c, "-7 0 L6 0 L5 19 L-4 19Z", SLATE, 1)
                oval(c, 3, 20, 7, 2, K)
        shape(c, "-5 1 Q-20 17 -9 27 Q0 33 13 27 L9 10 Q14 11 22 7 L19 1Z", W, 1)
        hair(c, (-10, 27, -5, 32, 11, 29, 13, 27), K, 2.2, 2)
        tilt = 7+2*sin(.24*n)
        with place(c, 0, 1, 1, tilt):
            mark(c, "-31 -2 L38 0", K, 1.4)
        shape(c, "-8 6 Q-16 8 -19 2 L-16 0 L-5 2Z", FACE, .95)
        hair(c, (-4, 26, -3, 22, -6, 14, -6, 11), SLATE, 1)
        oval(c, 4, 0, 8, 9, COAL)
        oval(c, 4, 2, 7, 7, FACE)
        for i in (-1, 1):
            oval(c, 4+3*i, 1, .9, 1.2, K)
            oval(c, 5+i*7, -6, 2, 2.5, K)
        hair(c, (1, 4, 3, 7, 5, 7, 7, 3), K, 1.1)
        with place(c, 0, 1, 1, tilt):
            for x in (-25, 31):
                with place(c, x, -3):
                    shape(c, "-4 -8 L4 -8 L5 20 L-5 18Z", COAL, .85)
                    hair(c, (1, 17, -4, 7, 4, -2, 1, -8), W, 1.8, 2, 101)
                    mark(c, "-3 -5 L-4 -14 M3 -4 L5 -11", K, 1.45)
    with place(c, 256, 282):
        shape(c, "-9 31 L-8 63 L11 63 L7 27Z", W, .9)
        mark(c, "-1 43 L1 62 M-11 63 L9 64", K, 1.5)
        shape(c, "-3 4 Q-13 8 -21 22 L-10 24 L-12 48 Q0 54 13 48 L10 20 "
              "Q12 29 18 18 L11 3Z", ASH, 1)
        shape(c, "-12 9 Q-4 18 6 20 L2 25 Q-9 20 -12 9", W, .7)
        shape(c, "11 8 Q21 17 11 26 L-7 19 L-5 14 L5 15Z", PEARL, .9)
        oval(c, 7, -6, 6, 8, K)
        oval(c, -3, -1, 9, 11, COAL)
        oval(c, -5, 2, 8, 8, FACE)
        mark(c, "-12 0 L-9 -5 L-1 -6 L3 1 L5 -8 L-7 -9Z")
        hair(c, (-14, 30, -4, 29, 4, 32, 13, 28), K, 2.2)
        mark(c, "-12 2 L-9 2 M-6 2 L-3 3 M-10 6 L-5 6", K, 1)


def _far_path(c, n):
    with place(c, 1025, 299):
        for j in (-1, 1):
            with place(c, 6*j, 44, 1, -j*3, j < 0):
                shape(c, "-6 3 Q-10 23 -5 47 L3 47 L8 13 L6 -4", SLATE, 1.1)
                shape(c, "-6 28 L3 29 L3 46 L-5 46", W, 1)
                mark(c, "-6 32 L3 34 M-6 36 L3 38 M-5 41 L3 43", K, 1.1)
                oval(c, 0, 49, 5, 2, K)
        oval(c, 1, -6, 8, 10, K)
        oval(c, 3, -15, 4, 3, K)
        shape(c, "-16 31 Q-10 22 -22 26 L-29 22 Q-16 0 -3 1 "
              "Q26 3 22 27 L13 30 L18 50 L-15 53Z", W, 1.45)
        mark(c, "-16 38 Q0 36 15 39 M-14 40 L-19 36 M-12 31 L-9 19", COAL, 1.7)
        mark(c, "-23 -17 L22 17", K, 1.9)
        shape(c, "-29 -21 L-18 -20 L-23 -2 L-31 -4Z", ASH, 1)
        oval(c, 18, 16, 4, 3, FACE)
    with place(c, 1082, 300):
        oval(c, 0, 0, 6, 9, K)
        oval(c, 2, 2, 5, 7, PEARL)
        mark(c, "2 1 L6 2 M3 5 L6 5", COAL, 1)
        shape(c, "-2 6 Q-15 6 -13 36 Q-9 49 16 42 L14 29 L7 22 L18 22 "
              "L17 16 L5 11", SLATE, 1.2)
        hair(c, (-2, 9, -3, 20, 3, 21, 14, 20), PEARL, 3.1)
        mark(c, "15 14 L29 18 M26 18 L26 22", COAL, 1)
        oval(c, 18, 16, 2, 2, FACE)
    with place(c, 1175, 300, 1, 2*sin(n*.23)):
        shape(c, "-7 5 L-15 5 L-17 -2 L-22 -1 Q-22 12 -11 14 L-10 42 "
              "L16 42 L7 5", PEARL, 1)
        oval(c, 0, 0, 6, 6, K)
        oval(c, 0, 2, 5, 5, FACE)
        mark(c, "-4 2 L-2 2 M0 2 L2 1 M-5 5 L1 19 L6 7", COAL, .9)
        mark(c, "-10 24 L11 21 M-6 39 L-8 51 M9 39 L7 51", K, 1.6)
        oval(c, -8, 51, 3, 1.2, K)
        oval(c, 7, 51, 3, 1.2, K)



def activity(c, n):
    _gatherers(c, n)
    _far_path(c, n)
    _chase(c, n)
    _carrier(c, n)
    _flower(c, n)
