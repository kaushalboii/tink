"""Seven villagers caught on the road in the last gust.

Positions are in the director's field at the back of each head. The
camera pulls out first. Poses then compress at different times before
the wind gets under the sleeves. Small figures lead the throw.
"""
from math import atan2, cos, degrees, hypot, radians, sin

from xcm.engine.brush import ease, key, place
from .strokes import K, W, hair, mark, oval, shape, wash, bloom

SKIN, FACE = 0xcfc0bf, 0xe5d8d5
DUST, COAL = 0x887e84, 0x373139
SILK = 0xf3edeb


def _pose(n, *keys):
    times, *tracks = zip(*keys)
    return tuple(key(n, *zip(times, values)) for values in tracks)


def _coil(c, x, y, s, turn, gray=False):
    with place(c, x, y, s, turn):
        color = wash(-15, -4, 13, 11, DUST, COAL, K) if gray else wash(-14, 1, 21, 0, COAL, K)
        shape(c, "-18 5 C-18 -12 7 -21 15 -8 Q27 1 16 13 "
              "Q25 21 13 25 Q3 25 0 20 Q-19 17 -18 5Z", color, 1.7)
        hair(c, (-17, 4, -18, -12, -3, -19, 11, -11), K, 4, 2)
        hair(c, (-9, 17, -13, 4, -2, -9, 9, -12), W, 1.6, 1, 92)
        hair(c, (12, 18, 19, 3, 0, 7, 16, -7), W, 1.1, 1, 73)
        hair(c, (-4, 22, -5, 1, 5, 5, 4, -8), K, 2.8, 1)


def _head(c, style, lean, wind):
    with place(c, angle=lean):
        if style == "sage":
            shape(c, "-27 4 Q-37 13 -30 -10 C-25 -46 29 -35 25 -5 L20 31 "
                  "L-11 24 Q-31 34 -32 24 L-36 14 L-41 14 L-29 3Z",
                  wash(-30, -23, -3, 12, FACE, SILK, DUST), 1.5)
            mark(c, "-26 -2 Q-30 16 -27 22 M-37 19 Q-34 20 -32 17", COAL, 1.4)
            shape(c, "-7 24 Q-26 -15 2 -31 C36 -31 33 20 22 32Z",
                  wash(-15, 14, 11, -11, K, COAL, K), 1.4)
            _coil(c, 22, -28, .86, 1+wind*27, True)
            hair(c, (-15, -8, -15, -24, -6, -31, 8, -36), DUST, 3.6, 1)
            hair(c, (-32, -2, -37, -21, -19, -29, -13, -31), W, 2.6, 2)
            hair(c, (-28, 6, -26, 23, -36, 26, -43, 29+10*wind), COAL, 2.4, 1)
        elif style == "veil":
            shape(c, "-15 15 Q-40 -6 -15 -24 Q7 -40 23 -8 Q20 10 15 36Z",
                  wash(-24, 3, 11, 21, COAL, K), 2)
            for i in range(4):
                hair(c, (-14+6*i, 3, -11, 28, 10-66*wind, 52, 9*i-80*wind, 71), K, 8, 2)
            hair(c, (-10, -21, 5, -1, -9, 50, 12-48*wind, 54), DUST, 2, 2)
        elif style == "carer":
            shape(c, "-30 -5 C-19 -44 38 -21 29 2 Q17 30 -16 25 Q-38 21 -30 -5Z",
                  wash(-25, -16, 9, 30, COAL, DUST, COAL), 1.6)
            _coil(c, -2, -14, .86, 53)
            _coil(c, -5, -15, .63, 105, True)
            hair(c, (-10, -9, -23, 6, 7, 7, 9, -7), W, 1.7, 2, 117)
            for j in (-1, 1):
                mark(c, f"0 -9 L{j*9} -34", K, 3)
                oval(c, j*10, -36, 4, 6, W)
                oval(c, j*10, -36, 4, 6, K, 175, 1.3)
        else:
            bulky = style == "vest"
            shape(c, "-26 16 Q-39 -15 -11 -27 C15 -45 38 -7 25 13 L27 26 "
                  "Q-2 21 -25 34Z", wash(-16, -17, 14, 15, K, COAL, K), 1.72)
            shape(c, "20 -2 Q26 -9 28 -1 L26 10 L30 17 Q22 18 20 12Z",
                  wash(20, 6, 30, 5, DUST, FACE), 1.31)
            hair(c, (24, 10, 20, 6, 21, 0, 27, -3), K, 1.8)
            hair(c, (24, -11, 19, -24, -15, -44, -33, -7), W, 2.78, 2, 62)
            if bulky:
                _coil(c, -20, -18, .83, 40-20*wind)
                _coil(c, -7, -20, .79, 76-7*wind, True)
            elif style != "child":
                _coil(c, 12, -19, .48, -12)
                hair(c, (1, -22, 13, -18, 21, -26, 29+42*wind, -7), K, 5, 2)


def _arm(c, a, b, end, r, color, opened, dark=False):
    """The back of the hand and both sleeves are tied to common joints."""
    for i, (p,q) in enumerate(((a,b),(b,end))):
        dx, dy = q[0]-p[0], q[1]-p[1]
        angle = degrees(atan2(dy, dx))
        length = hypot(dx,dy)/r
        with place(c, *p, r, angle):
            if i and not dark:
                with place(c, length, 0, .85, -4):
                    if opened:
                        shape(c, "-4 -9 C2 -19 15 -30 12 -19 L10 -12 "
                              "Q25 -28 29 -21 L19 -9 C30 -15 43 -15 38 -8 L24 -2 "
                              "Q45 -5 39 2 L24 6 Q40 7 34 13 L11 16 Q0 18 -6 13Z",
                              wash(13, -18, 15, 9, SILK, SKIN), 1.4)
                        mark(c, "2 -8 Q7 -10 12 -1 M9 5 Q11 7 18 4", DUST, .92)
                    else:
                        shape(c, "-5 11 L-4 -10 Q-1 -17 8 -12 Q16 -18 18 -9 "
                              "Q27 -9 23 -1 Q30 6 21 11 Q17 18 8 15Z",
                              wash(4, -11, 3, 16, SILK, SKIN, DUST), 1.5)
                        mark(c, "9 -9 L8 -4 M18 -8 L15 -2 M23 1 L19 4", DUST, .96)
            t = 19 if dark else (13 if i else 19)
            m = length*.5
            path = (f"-4 -17 Q{m} -22 {length} {-t} Q{length+12} 2 {length} {t} "
                    f"Q{m} {t+7} -4 17 Q-17 7 -4 -17Z")
            shape(c, path, wash(6, -18, 9, 22, DUST, color, color, COAL), 1.45)
            hair(c, (-3, -17, 0, -19, m, -19, length, -t), K, 2.5, 1)
            if i:
                hair(c, (length-5,-t, length+3,-2, length,11, length-6,t), COAL, 1.8)
                hair(c, (-4,-12, 4,-3, 7,8, -5,12), DUST, 1.8, 1)


def _coat(c, style, wind):
    vest = style == "vest"
    robe = style in ("sage", "veil")
    color = COAL if style=="sage" else (DUST if vest or robe else SILK)
    shade = wash(-55, 130, 67, 37, COAL, color, color, DUST if robe else SILK)
    if robe:
        edge = 108 + 64*wind
        shape(c, f"-39 100 Q-66 169 -31 259 Q53 283 {edge} 228 "
              f"Q{58+41*wind} 209 39 94Z", shade, 2.25)
        hair(c, (-7, 126, 1, 192, 0, 251, 86, 240), K, 3, 1, 189)
        hair(c, (24, 166, 34, 206, 61, 223, edge, 228), K, 2.4, 2)
        if style == "veil":
            shape(c, "-33 245 Q19 214 50 256 L39 273 L-40 276Z", SKIN, 1.7)
    else:
        edge = 76+30*wind
        shape(c, f"-45 86 C-42 109 -72 139 -65 181 Q-22 153 {edge} 157 "
              f"Q{49+wind*35} 139 49 90Z", shade, 2.3)
        hair(c, (-65,181, -47,163, 16,151, edge,157), COAL, 3, 2)
        hair(c, (32, 104, 18,134, 25,141, 68,153), COAL, 2, 1, 104)
    shape(c, "-57 36 Q-4 6 54 30 Q56 69 47 108 Q13 99 -51 117 Q-64 70 -57 36Z",
          shade, 1.8)
    hair(c, (-54, 37, -10, 3, 38, 20, 55, 25), W, 2, 1, 158)
    hair(c, (-45, 49, -19, 47, 0, 33, 13, 39), COAL, 2, 1, 132)
    hair(c, (39, 31, 13, 68, 54, 92, 41, 116), COAL, 2.8, 2, 206)
    if style == "carer":
        mark(c, "-43 28 Q20 46 50 99 M39 30 Q0 54 -36 107", COAL, 7)
        hair(c, (-43, 26, 19, 34, 38, 81, 51, 96), K, 2, 1)
    if style != "runner":
        shape(c, "-50 114 Q-22 92 47 100 L50 108 Q-13 104 -50 123Z", COAL, 1.7)
        hair(c, (-36, 116, -3, 98, 5, 107, 51, 104), DUST, 2, 2)


def _leg(c, side, kick):
    with place(c, side*24,128, 1,-side*(10+kick*38)):
        shape(c, "-26 -6 Q-44 41 -19 80 Q22 90 26 56 L35 5Z", wash(-24, 8, 13, 52, DUST, COAL, K), 2.2)
        with place(c, -1, 76, 1, side*12*kick):
            shape(c, "-20 0 Q8 -12 19 0 L12 55 L-14 54Z", wash(-17, 48, 16, 63, DUST, SILK, DUST), 1.8)
            for j in (10, 25, 41):
                hair(c, (-18,j, 0,j-8, 15,j+1, 18,j+2), COAL, 2.6)
            shape(c, "-14 48 Q-4 52 13 48 Q26 60 33 59 Q35 74 7 70 L-20 66Z", K, 2)
            hair(c, (-17,64, -4,67, 31,72, 31,62), DUST, 2, 2)


def _villager(c, x, y, s, angle, style, flinch, wind, flutter):
    light = style in ("carer", "runner", "child")
    robe = style in ("sage", "veil")
    skin = COAL if style == "sage" else (DUST if robe else FACE)
    with place(c,x,y,s,angle):
        if style == "child":
            arms = ((-65,73,-75-25*wind,96-90*wind), (61,51,80,-21-40*wind))
            lean = -7+18*wind
        elif style == "vest":
            # A low elbow first. The open wrist drops back below the elbow
            # between gusts and the profile finger fan turns with the sleeve.
            low = (90, 66, 115-26*flinch, 49-18*flinch)
            extended = (80-7*flutter, 9+8*flutter, 123-20*flutter, 24-43*flutter)
            near = tuple(j+(k-j)*wind for j,k in zip(low,extended))
            arms = ((-72, 72-46*wind, -44-108*wind, 81-77*wind), near)
            lean = 6*flinch+9*flutter
        elif style == "sage":
            arms = ((-65+16*wind, 87-34*wind, -86+22*wind, 144-104*flinch-51*wind),
                    (77, 89, 56+71*wind, 125-76*wind))
            lean = 12*flinch-23*wind
        elif style == "runner":
            arms = ((-70, 86-54*wind, -106-17*wind, 83-69*wind-25*flutter),
                    (61, 64, 82+49*wind, 88-9*flinch-43*wind))
            lean = -17*flinch+24*wind
        elif style == "carer":
            arms = ((-72, 76, -93, 125),
                    (60+11*wind, 62-29*wind, 28+72*wind, 77-65*wind-33*flutter))
            lean = 13*wind
        else:
            arms = ((-71,72,-66-26*wind,86-90*wind), (73,91,44+55*wind,127-155*wind))
            lean = -5+24*wind
        if not robe:
            for side in (-1,1):
                _leg(c,side, wind*(1+.18*flutter) if side==1 else .11*wind)
        for side,(a,b,u,v) in zip((-1,1),arms):
            _arm(c,(side*43,47),(a,b),(u,v),1.37 if robe else 1.34 if style=="vest" else .99,
                 skin, wind>.45 or light, dark=robe)
        _coat(c,style,wind)
        _head(c, style, lean, wind)


def _brace(n):
    """The close figure shields his face twice, holding each exposure."""
    return float(n >= 2566), float(2568 <= n <= 2570 or 2576 <= n <= 2578)


def retreat(c, n):
    # A held back view, one intake of breath, then a pair of wind drawings.
    t = min(n, 2554) if n < 2558 else min(n, 2559) if n < 2563 else n
    flutter = sin((n-2566)*1.16)*ease((n-2564)/3)
    ranks = (
        ("veil", _pose(t, (2548,-244,398,1.33,4), (2555,17,341,.97,-7),
                       (2559,74,358,.67,-3), (2563,43,371,.72,3), (2568,-83,402,.99,31))),
        ("child", _pose(t, (2548,431,686,.58,8), (2554,471,526,.43,6),
                        (2559,497,464,.29,3), (2563,460,488,.29,1), (2568,436,553,.55,-27))),
        ("runner", _pose(t, (2548,1116,505,1.24,5), (2554,898,432,.84,-9),
                         (2559,886,374,.49,-7), (2563,912,368,.55,5),
                         (2567,995,354,.66,35), (2580,1028,373,.7,41))),
        ("carer", _pose(t, (2548,462,569,1.67,-5), (2554,553,394,1.14,-3),
                        (2559,578,363,.64,0), (2563,565,383,.65,7),
                        (2566,576,389,.85,-13), (2570,594,439,.88,-6))),
        ("sister", _pose(t, (2548,1540,514,1.38,9), (2555,1275,521,.86,17),
                         (2559,1264,440,.59,12), (2563,1310,391,.69,14),
                         (2567,1223,397,1.13,29), (2574,1154,399,1.25,24))),
        ("sage", _pose(t, (2548,1519,365,3.17,-9), (2549,1264,284,2.92,5),
                       (2554,1174,271,2.1,5), (2559,1098,222,1.04,-7),
                       (2563,1092,266,1.12,-16), (2566,1214,209,1.86,18),
                       (2570,1235,171,1.98,5))),
        ("vest", _pose(t, (2548,-582,396,3.6,0), (2549,16,321,3.62,6),
                       (2554,190,244,2.04,1), (2559,307,229,1.5,3),
                       (2563,314,232,1.51,4), (2566,148,250,1.75,-8),
                       (2570,141,253,1.92,-12))),
    )
    # A dark lip to catch the feet. Dry crescents in the air lead the recoil.
    strength = ease((n-2556)/3)
    hair(c, (-44,605,308,566,1033,542,1461,389), K,153,2,199)
    for i in range(19):
        x, y = i*73, 525+15*cos(i*2.42)
        ink = W if i%4 else DUST
        bloom(c,x,y,101+42*sin(i*9),ink,84*strength)
        hair(c,(x-47,y+7,x+7,y-18,x+150,y-16,x+258,y-61),K,8,2,76)
    for side in (-1,1):
        with place(c, 638,218,1,0,side<0):
            for j in range(8):
                u = 10*sin(j*3.4)
                y = -186+u-48*ease((n-2558)/6)
                width = 11 if not j else 1.3+2*sin(j)**2
                hair(c, (486+u,y-39,439+u,y+78,407+u,19,192+u,107+u),
                     W, width,2,159*strength)
                hair(c, (531+u,162,385,239,290+u,136,204,165+u), W, width,1,64*strength)
    for j,(who,(x,y,s,a)) in enumerate(ranks):
        wind = ease((n-2563+j*.11)/3.1)
        brace = ease((n-2560-j*.32)/1.56)
        flick = flutter * (-1 if j%2 else 1)
        if who == "child" and n < 2564:
            # The small hand meets the carer's downturned fingers until the gust.
            _,(cx,cy,cs,ca) = ranks[3]
            dx,dy = -96*cs, 142*cs
            x = cx+dx*cos(radians(ca))-dy*sin(radians(ca))-80*s
            y = cy+dy*cos(radians(ca))+dx*sin(radians(ca))+37*s
        raised = flick
        if who == "vest":
            wind, raised = _brace(n)
            x -= 41*wind
            y -= 18*wind
        _villager(c,x+flick*9,y+flick*13,s,a+flick*6,who,brace,wind,raised)
    bloom(c, 569,523,337, W, 49)
    bloom(c, 878,514,264, W, 47)
