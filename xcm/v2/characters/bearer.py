"""Across the fruit seller's shoulder, then back to his farewell."""
from math import cos, radians, sin

from xcm.engine.brush import ease, key, place
from .figure import _hamper, basket_pose
from .strokes import K, W, hair, mark, oval, shape, wash

BAND = 0x4B4449


def offer(n):
    """Project the rim from his shoulder to Nian's support points."""
    a, b, z, *_, load = basket_pose(1853)
    u, v, angle = load
    t = ease((n-1840)/13)
    x = 703 - 2*(n-1838)
    y = 339 - 6*sin((n-1838)*.27)
    return (x + (a+u*z-x)*t, y + (b+v*z-y)*t, 1.09+(z-1.09)*t,
            -18+(angle+18)*t)


def _coat(c):
    shape(c, "-26 317 L182 285 L222 451 L-63 461Z",
          wash(38, 316, 84, 462, 0x453C40, 0x9B9390, 0x716A6B), 3)
    shape(c, "-17 254 Q2 290 -46 376 Q73 352 232 356 L178 208",
          wash(9, 276, 186, 355, 0x9F989B, 0xD6D1D0, 0xBBB6B9), 2.3)
    hair(c, (-41, 374, 39, 355, 225, 335, 229, 355), K, 5.7, 2)
    mark(c, "40 257 Q24 287 12 364 L25 362 Q26 318 40 257 M127 234 L164 310 L143 234")
    shape(c, "-29 253 L-22 291 Q70 252 196 254 L185 215Z",
          wash(-22, 274, 161, 258, BAND, 0x6E6767, 0x28232A), 2)
    hair(c, (-23, 291, 63, 248, 151, 246, 196, 254), K, 4.5, 2)
    hair(c, (-22, 285, 51, 256, 151, 241, 190, 248), W, 3, 1, 86)
    shape(c, "123 37 Q188 23 165 131 L130 124",
          wash(154, 44, 149, 120, 0xEFDAD1, W), 2.4)
    hair(c, (149, 42, 191, 62, 161, 132, 162, 136), K, 5, 2)
    shape(c, "-35 81 C-57 16 74 18 119 32 C151 37 171 153 204 212 "
          "L194 234 C124 207 49 253 -26 267 L-47 258 Q-43 212 -35 81",
          wash(-22, 33, 57, 253, 0xEAE6E4, 0xD2CECF, 0xB8B4B7), 2.6)
    hair(c, (-25, 266, 65, 239, 111, 205, 194, 232), K, 5, 2)
    hair(c, (183, 186, 205, 208, 214, 215, 193, 235), K, 7, 2)
    hair(c, (-21, 52, 7, 14, 116, 18, 138, 42), K, 5, 2)
    hair(c, (-41, 135, -44, 208, -55, 259, -33, 260), K, 5, 2)
    hair(c, (11, 163, 61, 80, 27, 30, 109, 38), W, 9, 2, 91)
    hair(c, (107, 170, 153, 160, 151, 195, 185, 198), BAND, 2, 2, 111)
    hair(c, (103, 33, 137, 68, 126, 113, 170, 170), W, 10, 2, 91)
    hair(c, (-13, 237, 42, 237, 147, 186, 162, 214), BAND, 4, 2, 85)


def _knot(c, tilt):
    with place(c, 6, -1, 1, tilt):
        shape(c, "-43 6 C-50 -56 -29 -64 16 -47 L42 -22 L48 34 L-10 58 "
              "Q-21 45 -37 40 Q-45 37 -43 6", wash(0, 41, 2, 6, W, 0xF6E3DC), 2)
        mark(c, "-38 24 C-58 -30 -46 -57 -3 -56 C48 -62 46 -32 49 25 "
             "Q22 24 5 38 L-8 23 L-12 32 L-28 3 Q-39 -2 -38 24")
        hair(c, (-40, 14, -56, -12, -47, -54, -8, -56), K, 3.7, 2)
        for j in range(6):
            hair(c, (-8+5*j, -39, 7+5*j, -22, -9+7*j, 12, 10+7*j, 30), W, 2+j%3, 2, 56)
        shape(c, "-22 14 C-36 2 -31 38 -13 31", 0xFFFAF5, 1.6)
        hair(c, (-27, 22, -27, 10, -17, 19, -21, 24), K, 1.6)
        shape(c, "-11 -37 L-18 -67 Q-7 -60 9 -61 Q44 -64 45 -34 "
              "Q31 -24 3 -30Z", wash(1, -56, 30, -29, 0xA39998, BAND), 2)
        shape(c, "9 -54 C-7 -80 29 -86 35 -55 Q39 -44 22 -42 Q7 -42 9 -54",
              wash(12, -73, 30, -43, 0xB8AFAF, BAND), 2.4)
        hair(c, (7, -53, 9, -34, 34, -40, 38, -55), K, 4, 2)
    shape(c, "-32 43 Q25 4 66 18 L76 27 Q39 24 -32 43", W, 2.3)
    hair(c, (59, 15, 75, 16, 76, 21, 79, 29), K, 5, 2)


def _deliver(c, n):
    lean = ease((n-1838)/9)
    x, y = 853-6*lean, 173+2.5*sin(.24*n)
    with place(c, x, y):
        _coat(c)
        _knot(c, -4*lean)
    cx, cy, scale, angle = offer(n)
    # The long arm curls around the bottom of the lip. Move its endpoint
    # with the rim while the planted shoulder takes up the shortening.
    a = radians(angle)
    u = cx+scale*(-28*cos(a)-50*sin(a))-x
    v = cy+scale*(-28*sin(a)+50*cos(a))-y
    # Project the two ends of the hand outline onto the arm. The wrist
    # narrows and rotates with the basket, including the last frame of the offer.
    turn = radians(angle+15)
    dx,dy = scale*cos(turn),scale*sin(turn)
    p,q = u+39*dx+20*dy, v+39*dy-20*dx
    r,s = u+45*dx-23*dy, v+45*dy+23*dx
    skin = wash(0, 58, -90, 209, 0xF1DDD4, 0xFCF2EB, W)
    with place(c, cx, cy, scale, angle):
        _hamper(c, n)
    with place(c, x, y):
        shape(c, f"{p} {q} C-66 151 -81 48 -16 48 C17 143 {r+48} {s-18} {r} {s}",
              skin, 2.4)
        hair(c, (-16, 48, -81, 48, -66, 151, p, q), K, 5, 2)
        hair(c, (-16, 48, 17, 143, r+48, s-18, r, s), K, 5.5, 2)
        hair(c, (-29, 94, -31, 138, r+42, s-36, r, s-7), W, 6, 2, 128)
        with place(c, u, v, scale, angle+15):
            # The thumb braces the wall while the curled fingers take the weight below.
            mark(c,"36 -18 L41 -18 L48 19 L41 19Z",W)
            shape(c, "39 -20 C23 -21 17 -29 5 -26 Q-4 -25 -12 -17 Q-17 -12 -23 -13 "
                  "C-29 -15 -29 -4 -17 -2 L-6 0 Q-1 3 -9 4 Q-15 5 -28 4 "
                  "C-36 3 -40 11 -34 15 Q-38 24 -28 26 Q-29 34 -19 34 "
                  "C-12 43 13 36 21 34 Q38 29 45 23",
                  wash(0,-26,28,6,0xF3DFD5,W,W),2.17)
            hair(c, (-27, -11, -26, -2, -14, -3, -4, 0), K, 3.2, 2)
            hair(c, (-4, -23, 7, -32, 21, -22, 34, -21), K, 3.4, 2)
            hair(c, (-34,15,-28,16,-20,18,-5,12),K,1.81,1)
            hair(c, (-28,26,-22,28,-14,26,-7,23),K,1.67)
            hair(c, (-20,34,-14,35,-9,34,-6,33),K,1.58)
            hair(c, (-5,2,4,-2,13,-8,23,-5),0x9C7871,1.51,1,153)
            hair(c, (26,29,32,25,38,24,43,13),0x9C7871,1.31,1,148)


def _enter(c, n):
    """An extreme foreground crop. His forearm holds the rim over the shoulder."""
    with place(c, 1140-1.4*(n-1823), -43+5*sin(.32*n), 1.7):
        _coat(c)
        with place(c, -87, -6, 1.17, 5):
            _hamper(c, n)
        mark(c, "-73 42 Q-60 7 -33 20 L-28 171 L-68 146 L-78 128", 0xDDD8D9)
        shape(c, "-45 42 Q-73 21 -137 51 L-155 -66 L-199 -66 "
              "Q-196 111 -166 126 Q-92 134 -72 128 Q-60 130 -62 153 "
              "Q-37 119 -45 42", wash(-120, 34, -75, 138, W, 0xEDD8CF, W), 2)
        hair(c, (-193, -62, -205, 47, -189, 119, -168, 126), K, 6, 2)
        hair(c, (-166, 126, -139, 129, -115, 137, -71, 127), K, 4, 2)
        hair(c, (-40, 46, -35, 94, -50, 131, -62, 153), K, 5, 2)
        hair(c, (-151, 78, -133, 58, -136, 45, -119, 24), BAND, 2.1, 2)


def _wave(c, n):
    with place(c, 1139+2.2*(n-1853), 37+.96*(n-1853), 1.11):
        cloth = wash(-88, 35, -10, 279, W, 0xC8C3C5, 0xB4AFB2)
        skin = wash(0, 46, -47, 136, W, 0xF1DBD0)
        shape(c, "-136 317 L67 293 L121 563 L-244 554Z", 0x746C70, 2)
        shape(c, "48 82 Q112 69 145 216 Q167 258 210 296 L190 337 "
              "Q79 301 47 201", skin, 2.2)
        shape(c, "-135 305 L83 313 L122 425 Q-117 463 -213 383Z", cloth, 2.6)
        hair(c, (-95, 338, -114, 378, -120, 389, -122, 420), K, 4, 2)
        shape(c, "-101 50 Q-27 39 102 95 C98 175 80 232 84 322 "
              "Q-38 363 -141 322 L-176 276 Q-142 196 -142 111",
              cloth, 2.9)
        shape(c, "-47 6 L39 7 L50 88 L2 164 Q-72 126 -47 6", skin, 2.5)
        mark(c, "-40 49 Q-23 90 11 81 L-31 98 Q-11 133 0 140 Q-41 117 -40 49")
        shape(c, "-62 48 L-34 57 Q-31 122 6 155 L-23 189 Q-60 133 -62 48", W, 2.1)
        shape(c, "44 50 Q49 119 -29 173 Q-113 255 -119 308 L-88 322 "
              "C-59 245 93 178 67 95Z", W, 2)
        hair(c, (-117, 311, -123, 259, -29, 173, 8, 135), K, 5, 2)
        shape(c, "-152 313 Q-63 310 -15 327 Q37 343 81 322 L77 353 "
              "Q-37 359 -152 331Z", BAND, 2.6)
        hair(c, (-132, 311, -64, 313, -20, 325, 22, 350), K, 9, 1)
        hair(c, (-176, 275, -173, 260, -146, 208, -142, 148), K, 5.6, 2)
        hair(c, (65, 268, 49, 234, 45, 211, 44, 190), W, 14, 2, 74)
        with place(c, -105, 62, 1, -4*sin(n*.33)):
            shape(c, "5 -4 Q8 55 -41 108 L-139 78 Q-170 31 -152 -58 "
                  "L-193 -79 Q-215 -100 -183 -95 L-162 -89 L-185 -158 "
                  "Q-183 -176 -173 -163 L-145 -106 L-151 -170 Q-146 -186 -138 -168 "
                  "L-126 -108 L-111 -170 Q-102 -181 -99 -169 L-109 -105 "
                  "L-85 -150 Q-72 -159 -75 -136 L-86 -94 Q-89 -74 -96 -53 "
                  "L-96 0 Q-22 -10 5 -4", skin, 2.2)
            hair(c, (-154, -57, -169, 5, -157, 68, -137, 78), K, 6, 2)
            hair(c, (-140, 78, -113, 97, -54, 94, -41, 108), K, 5, 2)
            hair(c, (3, -4, 9, 35, -5, 75, -41, 108), K, 5, 2)
            hair(c, (-124, -40, -118, -53, -105, -58, -91, -65), K, 2, 2)
        with place(c, 0, 0, 1, 9+2*sin(.26*n)):
            shape(c, "-53 -31 Q-87 33 -68 67 Q-50 93 -9 83 "
                  "Q27 80 41 34 Q66 37 60 10 Q57 -2 50 1 L44 -45Z",
                  wash(-43, -6, -3, 71, W, 0xF0D8CB, 0xFFF9F5), 2)
            mark(c, "-60 -15 C-58 -89 56 -83 56 -32 L49 7 L35 20 "
                 "Q38 -51 11 -39 L-10 -33 Q-37 -46 -60 -15")
            hair(c, (-68, 66, -49, 91, -9, 88, 9, 74), K, 3.3, 2)
            for i, x in enumerate((-43, 3)):
                with place(c, x, 0):
                    shape(c, "-12 3 Q-7 -10 12 -3 L15 3 Q2 4 -12 3", W, 1.35)
                    oval(c, -5+sin(.3*n), 1, 3.7, 4.4, K)
                    oval(c, -4, -1, 1, 1, W)
                    hair(c, (-15, -7, -12, -15-i*4, 6, -16, 14, -9), K, 6, 2)
                    for j in range(4):
                        hair(c, (-9+5*j, -10, -10+5*j, -13, -8+5*j, -17, -11+5*j, -19), K, 2)
            mark(c, "-23 1 L-28 23 L-16 24", K, 2.1)
            shape(c, "-37 35 Q-18 31 2 40 Q-11 66 -29 63 Q-39 60 -37 35", W, 2.1)
            for j in range(4):
                hair(c, (-34+6*j, 83, -34+6*j, 81, -33+6*j, 74, -35+6*j, 69), K, 1.6)


def bearer(c, n):
    if n < 1823:
        return
    if n < 1838:
        _enter(c, n)
    elif n < 1853:
        _deliver(c, n)
    else:
        _wave(c, n)
