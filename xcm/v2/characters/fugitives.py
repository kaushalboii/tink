"""The valley, then the family blown backwards on the village road.

Poses are measured from the eyes. Positive local y runs down the robe.
A separate field track moves the camera past each depth plane.
"""
from math import atan2, cos, degrees, hypot, radians, sin

from xcm.engine.brush import key, place
from .strokes import K, W, bloom, hair, mark, oval, shape, wash

INK = 0x201B22
SMOKE = 0x504951
GREY = 0x8F8181
SILK = 0xEEE5E2
CREAM = 0xFFF9F5
ASH = 0xBAAAA5


def _pose(n, *keys):
    times, *tracks = zip(*keys)
    return tuple(key(n, *zip(times, values)) for values in tracks)


def _knot(c, x, y, size, tilt=0, colour=K):
    with place(c, x, y, size, tilt):
        mark(c, "-11 6 Q-18 -4 -6 -11 C3 -18 18 -10 10 2 Q8 8 -1 8Z", colour)
        hair(c, (-7,5,-25,-7,0,-18,11,-8), colour, 1.8, 1)
        hair(c, (12,-3,12,4,4,9,1,7), colour, 1, 1)
        hair(c, (-7,2,-12,-6,-4,-10,2,-10), W, 1.1, 1, 126)
        hair(c, (6,-7,10,-5,8,3,-2,4), W, 1.3, 1, 83)


def _ear(c, x, y):
    with place(c, x, y):
        shape(c, "-2 -3 C3 -10 9 -3 4 5 Q1 10 -3 9",
              wash(1,-5,3,9,CREAM,ASH,SILK), .92)
        hair(c, (0,-1,2,-5,6,-1,1,3), SMOKE, 1.45)
        hair(c, (3,7,1,6,-1,7,-4,10), K, 1.2)


def _gasp(c, x, y, w, amount):
    with place(c, x, y, w):
        c.scale(1, amount)
        mark(c, "-8 1 C-8 -7 3 -7 6 -3 Q10 2 7 5 Q5 7 1 5 Q-8 6 -8 1Z", INK)
        mark(c, "-5 0 C-4 -5 4 -4 6 -1 Q2 -2 -5 0", CREAM)
        mark(c, "-5 4 Q0 -1 6 3 Q5 5 1 4Z", 0xB6938D)
        hair(c, (-6,8,-4,7,3,9,6,7), SMOKE, .85)


def _watch(c, x, y, side, look, alarm, stern=False, shut=False):
    """Separate pupil movement, lifted inner brows and the squeeze on the cry."""
    with place(c, x, y, flip=side < 0):
        if shut:
            hair(c, (4,-4,1,-4,-1,-1,-4,0), K, 1.55)
            hair(c, (-4,0,0,-1,2,2,5,1), K, 1.25)
            mark(c, "1 4 L4 3 M4 5 L6 4", GREY, .55)
        elif stern:
            mark(c, "-5 1 Q-2 -4 5 -2 Q3 3 -5 1", SILK)
            oval(c, side*look, -.3, 1.62, 1.62, INK)
            hair(c, (-5,1,-1,-3,4,-1,6,-3), K, 1.82)
            hair(c, (-3,2,0,2,3,2,5,0), INK, .73)
        else:
            oval(c, 0, 0, 2.35, 2.65, CREAM)
            oval(c, side*look, -.4, 1.35, 1.95, INK)
            oval(c, side*look-.25, -1.36, .43, .42, W)
            hair(c, (-3,-1,-2,-4,2,-4,4,-1), INK, 1.18)
            hair(c, (1,3,2,2,4,1,5,1), GREY, .7)
        with place(c, 0, -5 - 3*alarm, 1, (-20 if stern or shut else 14)):
            hair(c, (-5,0,-3,-2,3,-2,7,1), K, 3.6 if stern else 1.59, 1)


def _head(c, who, yaw, alarm=1, look=0, shut=False):
    """Three different jaw shapes. Mirror at the camera, then move landmarks."""
    man = who == "runner"
    woman = who == "mother"
    colour = wash(-20,7,18,-8,0x726971,ASH,0xD4BDB8,SILK)
    with place(c, flip=yaw > 0):
        turn = abs(yaw)
        if man:
            _knot(c, 8, -22, .59, 18)
            mark(c, "-14 -21 Q2 -30 21 -16 L19 4 L10 -7Z")
            contour = "-20 -12 Q-20 -24 -1 -23 Q20 -26 18 -2 Q21 11 16 22 Q9 29 -17 25 Q-22 24 -20 -12Z"
        elif woman:
            _knot(c, 20, -20, .89, 21)
            contour = "-24 2 C-26 -22 -5 -32 16 -17 Q23 -13 22 5 C32 21 11 26 -3 24 Q-26 23 -24 2Z"
        else:
            _knot(c, 6, -32, 1.02, 17)
            _knot(c, 17, -27, .84, 37)
            mark(c, "-15 -14 C-10 -38 33 -31 20 7 Q16 15 9 15Z")
            hair(c, (-1,-28,17,-24,33,-38,38,-41), K, 2.4, 2)
            oval(c, 38, -41, 1.8, 1.55, K)
            contour = "-20 -4 Q-20 -28 -3 -25 Q22 -26 17 2 C21 17 10 28 -2 27 C-20 24 -20 12 -20 -4Z"
        shape(c, contour, colour, 1.04)
        hair(c, (-17,-16,-21,-8,-23,12,-15,21), K, 1.48, 2)
        if man:
            mark(c, "-20 -17 Q-14 -20 -10 -15 C-2 -20 11 -24 13 -16 L17 2 L20 -1 Q25 -26 -4 -25 Q-15 -24 -20 -17")
            for i in range(4):
                x = i*3-8-turn*3
                hair(c, (x,24,x-1,23,x-2,22,x-2,20+i%2), INK, .95, 1)
        elif woman:
            mark(c, "-24 -6 C-28 -35 29 -35 22 4 Q17 3 14 -2 Q13 -17 -9 -19Z")
            shape(c, "-26 -9 C-19 -33 17 -34 21 1 Q13 -12 -7 -16 L-26 -5Z",
                  wash(-22,-15,18,-12,ASH,CREAM,SMOKE), .8)
            shape(c, "-5 -19 Q-11 -31 0 -30 Q3 -25 -5 -19 Q5 -30 10 -24 Q8 -19 -5 -19Z", ASH, 1)
            hair(c, (1,-23,14,-23,10,-15,19,-8), W, 1.4, 1)
        else:
            mark(c, "-21 -7 C-24 -38 32 -32 18 3 Q10 -1 8 -18 Q-3 -15 -11 -20 Q-16 -19 -21 -7")
            hair(c, (-18,-20,-10,-38,19,-28,21,-9), K, 2.21, 2)
            hair(c, (-8,-24,6,-29,15,-26,18,-16), W, 1.2, 2, 87)
            mark(c, "-19 6 Q-16 24 -2 26 Q-17 28 -19 6", GREY, a=85)
        _ear(c, 18 - 4*turn, 5)
        shift = -7*turn
        with place(c, shift, 0):
            for side in (-1, 1):
                _watch(c, side*(8 - (2*turn if side<0 else 0)), side*turn, side,
                       -look if yaw > 0 else look, alarm, man, shut)
            if man:
                mark(c, "-2 -3 L-4 10 L2 10 L-2 9Z", INK)
                shape(c, "12 7 Q9 12 13 13 Q16 11 12 7", CREAM, .52)
            else:
                oval(c, -turn*3, 6, .86, .85, INK)
                hair(c, (7,8,8,7,11,8,14,7), 0xBC786A, 1.8, 1, 116)
            _gasp(c, -turn*2, 15, .99 if man or woman else .81, .32+.65*alarm)


def _old(c, beard, back=False):
    if beard:
        _knot(c, -7,-30,.75,-15,SMOKE)
        mark(c, "-21 2 C-26 -37 10 -35 19 -12 L17 9Z", SMOKE)
    else:
        shape(c, "-34 27 L-23 -10 C-14 -37 21 -33 21 -13 L32 30 L5 57Z",
              wash(-21,1,20,11,INK,SMOKE,GREY,INK), 1)
        hair(c, (-27,25,-24,-35,13,-35,21,-15), ASH, 1.5, 2)
    if back:
        return
    colour = wash(-14,17,10,-20,GREY,ASH,0xDBBFB1,SILK)
    shape(c, "-18 2 Q-21 -26 0 -23 Q20 -24 19 -2 C26 17 10 25 0 23 Q-23 24 -18 2Z", colour, 1.1)
    hair(c, (-13,-12,-9,-15,2,-13,9,-15), GREY, .78)
    hair(c, (-8,-10,-5,-12,2,-10,8,-13), SMOKE, .72)
    for side in (-1, 1):
        with place(c, flip=side < 0):
            if beard:
                _ear(c, 19, 4)
                hair(c, (3,-5,8,-10,20,-9,31,-1), INK, 2.9, 1)
            else:
                shape(c, "5 -7 Q10 -12 13 -5 L6 -4Z", SILK, .6)
                mark(c, "11 2 L16 5 M12 4 L16 8 M7 11 Q14 15 12 20", GREY, .91)
            oval(c, 7, 1, 2.2, 2.3, SILK)
            oval(c, 7, 1, 1.46, 1.65, K)
            hair(c, (6,3,7,4,9,4,11,3), SMOKE, .78)
    if beard:
        _gasp(c, 1, 12, .59, .62)
        hair(c, (-1,10,-3,10,-18,31,-31,24), INK, 4.4, 1)
        hair(c, (4,10,10,17,20,22,21,32), INK, 4.7, 1)
        hair(c, (11,20,20,25,15,28,23,33), SMOKE, 1.5, 2)
    else:
        mark(c, "-4 6 Q-6 11 3 8 Q1 12 -4 10Z", INK)
        _gasp(c, 1, 16, .66, .64)
        hair(c, (-27,21,-21,8,-19,-11,-16,-13), ASH, 6, 2)
        hair(c, (24,15,20,-11,15,-19,9,-21), SMOKE, 4, 1)


def _fingers(c, curl):
    if curl:
        shape(c, "-2 -11 Q8 -12 14 -7 L14 6 Q10 11 -2 10 Q-8 4 -2 -11",
              wash(0,8,4,-9,ASH,CREAM), 1.4)
        mark(c, "10 -8 L9 -2 M5 -9 L4 -2 M-1 -9 L-1 -4 M14 2 Q11 -6 7 4", SMOKE, .94)
    else:
        shape(c, "-6 -6 Q-1 -13 4 -18 Q8 -17 4 -8 L16 -13 Q21 -12 11 -5 "
              "Q29 -7 22 -2 L12 1 Q26 5 20 8 L10 6 Q18 13 14 13 Q-1 12 -7 6",
              wash(0,9,10,-10,ASH,CREAM), 1.08)
        hair(c, (0,-5,5,-3,6,1,4,4), GREY, 1)


def _sleeve(c, side, tip, dark=False, wide=False, bend=0):
    """Hang excess cloth under the forearm even if the hand is raised."""
    x, y = side*31, 39
    dx, dy = tip[0]-x, tip[1]-y
    r = hypot(dx,dy)
    cloth = (0x95878A,SMOKE,INK) if dark else (SILK,0xBCAFAF,0x72686E)
    with place(c, x,y,1,degrees(atan2(dy,dx))):
        if not dark and not wide:
            with place(c,r+1,0,1.36 if side<0 else .96,-bend*.85*side):
                _fingers(c, True)
        with place(c):
            c.scale(1,-1 if side<0 else 1)
            m = r*.5
            v = 40 if dark or wide else 21
            end = r + (9 if dark else 23 if wide else 0)
            if wide or dark:
                # On the turn the sleeve mouth opens out behind the wrist.
                body = (f"-6 -15 C{m} -19 {r+9} -20 {end+5} -49 "
                        f"Q{end+18} -19 {end} 17 C{m} 47 6 23 -9 14 Q-26 6 -6 -15")
                hair(c, (end+5,-49,end+18,-19,end,17,m,27), INK, 3.2, 2)
            else:
                body = (f"-11 -17 Q{m} {-26+bend} {r} -14 Q{r+10} 1 {r} 14 "
                        f"Q{m-2} {23+bend} -10 17")
            shape(c, body, wash(0,-19,0,v,*cloth), 1.39)
            if dark or wide:
                hair(c, (-6,-15,m,-19,r+9,-20,end+5,-49), INK, 2.15, 1)
                hair(c, (end-4,-33,end+1,-17,end,12,end-14,20), SMOKE, 1.72)
            else:
                hair(c, (-11,-17,m*.5,bend-22,m+3,bend-16,r,-15), INK, 2.15, 1)
                hair(c, (end-8,-13,end+5,1,end-4,v-5,end-14,v), SMOKE, 1.72)
                hair(c, (r*.29,9,m,13+bend*.5,m+3,12+bend*.5,m+9,11+bend*.5), INK, 1.6, 2, 130)
            hair(c, (-2,10,6,3,11,-4,m,-8), GREY if not dark else ASH, 2.5, 2, 122)


def _leg(c, side, step, dark=False):
    """A foreshortened knee, calf wrap and brushy sole swing as one."""
    with place(c, 19*side,139,1,-side*(5-step*9)):
        shape(c, "-27 -4 Q-25 26 -18 39 C-30 65 16 71 25 40 Q29 33 29 3",
              wash(0,17,7,64,SMOKE,K if dark else GREY,INK), 1.75)
        with place(c,0,45,1,side*(22*step-7)):
            c.scale(1+.28*max(0,step), 1-.4*abs(step))
            shape(c, "-18 -6 Q3 -11 18 -2 L13 52 L-11 51Z", wash(-18,1,16,4,ASH,SILK,GREY), 1.2)
            for y in (3,14,24,33):
                hair(c, (-16,y,0,y-5,8,y+8,16,y+1), SMOKE, 1.45)
            with place(c, 0,47,.82+max(0,step)*.23,side*step*18):
                shape(c, "-17 -5 C-15 -12 15 -12 20 -3 L23 12 Q17 23 -16 19 Q-23 14 -17 -5",
                      wash(1,0,4,21,INK,SMOKE,K), 1.92)
                if step>.6:
                    oval(c,1,7,21,30,INK)
                    oval(c,2,9,19,29,wash(-16,7,15,-4,SMOKE,K))
                    hair(c, (-13,-9,-13,-15,4,-27,17,-4), ASH, 1.33)
                else:
                    hair(c, (-21,14,-14,22,10,20,20,17), ASH, 1.5)


def _coat(c, dark, back, skirt, kick):
    if skirt:
        hem = "Q48 171 29 217 Q-21 242 -72 209 Q-45 169 -34 118"
    else:
        hem = f"Q{52+kick*10} 148 {52+kick*19} 165 Q7 {184-kick*13} -54 162 Q-51 134 -42 119"
    shade = (INK,SMOKE,0x706369,SMOKE) if dark else (0x645B5F,0xA99D9C,0xBDB0AE,SILK)
    if back:
        shade = (0x4F464D,0x756E72,0x82797F,0xC6BABC) if dark else (SMOKE,GREY,ASH,CREAM)
    shape(c, "36 113 "+hem+"Z", wash(-40,180,51,135,*shade), 1.93)
    hair(c, (-41,123,-24,123,27,126,48,140), INK, 3, 1)
    hair(c, (-21,177,-16,142,14,149,23,119), K, 2, 1, 99)
    hair(c, (-42,158,-38,146,-35,143,-31,141), GREY, 3, 2)
    if skirt:
        hair(c, (12,119,32,169,-5,195,-44,230), K, 2.4, 2)
    shape(c, "-21 16 Q-44 19 -41 46 Q-43 71 -44 113 Q-11 136 41 116 "
          "Q37 64 43 43 Q41 16 21 17 Q2 9 -21 16", wash(-45,93,43,49,*shade), 1.55)
    if back:
        mark(c,"-39 21 Q-3 5 35 21 Q23 27 0 21 Q-18 22 -39 21")
        hair(c,(-33,51,-21,95,-27,108,-7,113),INK,2.5,1,111)
        hair(c,(36,42,39,61,28,89,24,109),W,2.8,1,143)
    else:
        shape(c,"-20 16 Q0 49 8 67 L24 14Z",wash(-16,29,11,53,GREY,ASH),1.4)
        cloth = wash(-14,20,20,44,SMOKE,GREY) if dark else wash(-14,20,20,44,GREY,0xCCBEBA)
        shape(c,"-18 14 Q-15 38 1 56 L-5 70 Q-28 43 -29 18Z",cloth,1.25)
        shape(c,"18 14 Q-19 61 -13 119 L0 119 Q-3 68 29 19Z",cloth,1.25)
        hair(c, (21,15,-6,51,-19,106,-13,120), INK, 2.6, 2)
        hair(c, (46,48,35,66,50,99,33,117), INK, 2.15, 1)
        hair(c, (-40,71,-42,101,-23,114,-20,114), GREY, 2.1, 1)
    shape(c,"-45 110 Q-11 123 41 111 L42 120 Q7 135 -45 119Z",wash(0,104,4,126,SMOKE,K),1.4)
    hair(c, (-44,116,-5,122,26,116,37,115), ASH, 1.4, 2)


def _infant(c, lift=0):
    """Both forearms retain contact with the swaddle while the mother runs."""
    with place(c, -3, lift):
        shape(c, "-33 35 Q14 38 4 84 Q-19 108 -53 69Z",wash(-49,69,-6,67,GREY,INK,SMOKE),2)
        shape(c, "-46 11 C-22 8 -12 30 -21 40 Q-30 61 -53 52 C-72 41 -65 14 -46 11",
              wash(-53,6,-34,48,CREAM,ASH,GREY),1.4)
        mark(c, "-55 46 Q-41 42 -31 47 L-39 52 L-58 56Z")
        hair(c, (-51,50,-63,46,-69,23,-52,13), K, 2, 2)
        hair(c, (-35,18,-16,25,-44,40,-29,49), W, 3.2, 2, 125)
        hair(c, (-53,11,-47,6,-40,17,-41,21), SMOKE, 2.2, 2)
        hair(c, (-41,13,-41,8,-39,9,-34,7), INK, 1.4)
        hair(c, (-61,55,-43,65,-49,69,-39,73), ASH, 3, 1)
        shape(c, "27 60 Q5 65 -32 74 C-55 73 -62 93 -43 103 L22 101 Q44 80 27 60",
              wash(0,64,0,100,SILK,ASH,GREY), 1.45)
        shape(c, "33 21 C65 36 54 89 34 104 Q22 109 11 103 Q20 84 9 68 L23 63 Q18 42 33 21",
              wash(18,83,50,66,ASH,SILK,CREAM),1.24)
        hair(c, (10,68,26,67,35,89,30,105), SMOKE, 1.9, 1)
        hair(c, (14,69,24,82,13,92,21,103), K, 1.7)
        shape(c, "-55 60 L-20 30 Q-21 21 -14 19 Q-9 16 -3 22 L-1 29 Q-18 53 -40 78 "
              "C-55 90 -69 71 -55 60", wash(-32,42,-8,59,ASH,GREY), 1.8)
        mark(c, "-20 32 Q-9 26 -5 37 M-10 22 L-6 26 M-14 23 L-11 28 M-18 25 L-15 28", SMOKE, .78)
        mark(c, "-55 60 Q-39 65 -40 78 Q-36 72 -35 72 Q-42 58 -48 55Z", SMOKE)
        hair(c, (-44,80,-28,72,-21,49,-4,35), INK, 2, 2)


def _backs(c, who):
    if who == "mother":
        _knot(c,19,-14,.84,9)
        _knot(c,-19,-14,.84,9)
    else:
        _knot(c,0,-24,.92 if who == "runner" else 1.18)
    mark(c, "-22 4 C-27 -24 -2 -28 17 -18 Q27 -6 19 9 Q21 16 11 18 L-11 18 Q-26 17 -22 4")
    hair(c, (-21,14,-29,5,-22,-20,-12,-22), K, 3.2, 2)
    hair(c, (16,17,9,5,26,-6,6,-22), GREY, 1.4, 2, 110)
    if who == "runner":
        shape(c, "-14 -15 L-17 -25 L-5 -20 L0 -26 L5 -20 L15 -25 L13 -14Z", wash(-11,-20,12,-20,SMOKE,GREY,INK), 1.22)


def _neighbour(c,n,who,x,y,s,lean,arms,step,turn,yaw,tilt,alarm):
    old = who in ("elder","grandmother")
    skirt = who in ("elder","young")
    back = n < turn
    with place(c, x,y,s,lean):
        bloom(c, 0,92,118,W,88)
        for side in (-1,1):
            _leg(c,side,step*side*(.21 if skirt else 1))
        if back:
            for side,tip in zip((-1,1),arms):
                _sleeve(c,side,tip,old,wide=skirt)
        _coat(c,old,back,skirt,step)
        if not back:
            if who == "mother":
                _infant(c,3*step)
            elif who == "grandmother":
                with place(c,0,step*6):
                    shape(c, "-15 19 C-51 7 -66 124 -22 99 Q-5 89 7 70 L-9 56 Q-26 61 -24 47",
                          wash(-47,53,-13,79,GREY,SMOKE,INK), 1.4)
                    shape(c, "20 17 Q54 17 51 91 Q34 129 -5 86 L8 69 Q24 73 24 52",
                          wash(16,34,48,96,INK,SMOKE,GREY),1.65)
                    for x,y,r in ((-7,70,-41),(14,83,-157)):
                        with place(c,x,y,.84,r):
                            _fingers(c,True)
                    hair(c,(-24,66,-13,51,-8,95,-6,83),ASH,2,1)
            else:
                for side,tip in zip((-1,1),arms):
                    _sleeve(c,side,tip,old,wide=skirt,
                            bend=(-22 if side>0 else 7)*key(n,(2381,.15),(2388,1),(2402,1)))
        with place(c, 0,0,1,tilt-lean):
            if old:
                _old(c,who=="elder",back)
            elif back:
                _backs(c,who)
            else:
                _head(c, who, yaw, alarm, -.65 if who=="runner" else .65,
                      shut=who=="mother" and n>=2405)


def valley(c, n):
    """The fast pair leads. The old woman on the vanishing point turns last."""
    if n < 2363:
        return
    # The camera hesitates at the two changes of direction.
    t = min(n,2366) if n<2369 else 2376 if 2376<=n<2379 else n
    t = 2396 if 2396<=n<2399 else 2406 if 2406<=n<2410 else t
    # Each track gives x, eye height, field scale and lean about the eye.
    grandmother = _pose(t, (2363,544,563,.34,-11),(2366,565,525,.3,-10),
                        (2375,641,488,.21,1),(2382,653,484,.21,2),
                        (2391,650,457,.46,1),(2396,650,454,.74,7),
                        (2403,654,461,.94,1),(2406,654,464,1.21,4),
                        (2410,652,460,1.48,1))
    swing = sin((t-2388)*.5)
    _neighbour(c,n,"grandmother",*grandmother,((-16,88),(37,99)),swing,2387,0,-1,1)
    mother = _pose(t, (2363,296,548,1.08,16),(2364,301,483,1.06,13),
                   (2366,327,449,.91,-5),(2373,417,427,.56,-11),
                   (2378,426,423,.52,-12),(2382,452,408,.52,-4),
                   (2386,464,396,.57,-2),(2391,458,401,.64,-1),
                   (2395,452,391,.76,4),(2400,445,385,.86,5),
                   (2404,412,363,1.08,10),(2406,373,370,1.69,8),
                   (2410,321,374,2.42,2))
    _neighbour(c,n,"mother",*mother,((-67,71),(59,62)),
               sin(.72*(t-2385)),2385,-.34,key(t,(2394,-7),(2406,16)),
               key(t,(2388,.18),(2401,.5),(2406,1.04)))
    elder = _pose(t, (2363,924,559,.76,32),(2365,869,470,.76,31),
                  (2373,794,440,.58,11),(2382,792,416,.58,5),
                  (2388,809,394,.7,15),(2395,838,379,.83,8),
                  (2402,889,388,1.03,17),(2406,931,363,1.43,8),
                  (2410,956,346,1.88,3))
    lx,ly,rx,ry = _pose(t,(2366,-57,91,52,91),(2382,-54,55,60,70),
                        (2388,-99,26,89,59),(2394,-91,36,66,91),
                        (2399,-85,92,62,90),(2406,-62,102,58,90))
    _neighbour(c,n,"elder",*elder,((lx,ly),(rx,ry)),sin(.46*t),2383,.2,-1,1)
    runner = _pose(t, (2363,-123,437,2.43,1),(2364,-9,384,2.28,-8),
                   (2366,61,354,1.76,-6),(2369,107,310,1.51,-8),
                   (2374,237,287,1.04,-7),(2378,266,294,.98,-4),
                   (2382,321,283,.98,6),(2384,335,282,.97,0),
                   (2388,283,282,1.15,-3),(2392,249,282,1.31,-3),
                   (2394,215,294,1.64,0),(2396,166,280,2.09,1),
                   (2400,98,253,2.99,-2),(2402,-129,227,3.25,-7),
                   (2405,-528,199,3.83,0))
    lx,ly,rx,ry = _pose(t,(2368,-77,67,67,57),(2376,-103,71,60,58),
                        (2381,-72,73,43,47),(2382,-52,47,43,21),
                        (2385,-69,45,59,50),(2388,-99,71,71,48),
                        (2392,-112,65,88,40),(2396,-92,102,79,88),
                        (2403,-72,108,68,95))
    if n<2406:
        _neighbour(c,n,"runner",*runner,((lx,ly),(rx,ry)),
                   key(t,(2379,-.6),(2384,-1),(2388,1),(2390,1),(2394,-1)),
                   2381,key(t,(2382,.97),(2386,-.26),(2398,-.81)),
                   -3,key(t,(2381,.6),(2389,.14),(2394,.91),(2400,.6)))
    if n<2405:
        young = _pose(t, (2363,1308,530,1.87,11),(2366,1210,427,1.46,13),
                      (2376,1017,328,.89,15),(2381,1018,300,1,13),
                      (2384,1032,284,1.09,2),(2388,1099,265,1.55,3),
                      (2392,1133,257,1.89,-2),(2395,1206,269,2.44,-5),
                      (2400,1306,203,3.28,4),(2405,1738,136,3.99,3))
        lx,ly,rx,ry = _pose(t,(2370,-58,44,43,85),(2377,-52,44,39,69),
                            (2384,-97,25,97,67),(2386,-81,68,114,83),
                            (2389,-61,101,59,107),(2394,-23,112,49,90),
                            (2399,-43,101,68,96))
        _neighbour(c,n,"young",*young,((lx,ly),(rx,ry)),sin(.5*t),
                   2376,key(t,(2376,-.94),(2383,.1),(2395,.75)),-4,.93)


# In the long shot the entire crowd fits under one lock of the mane.
def _step(c, side, high, kid=False, heavy=False):
    with place(c,11*side if not kid else 4*side,70 if not kid else 20,
               .42 if kid else 1,-side*high):
        shape(c, "-11 -9 Q-19 15 -9 24 L9 23 Q21 13 9 -7",
              INK if heavy else wash(-16,0,9,24,ASH,GREY,SMOKE),1.24)
        with place(c,0,21,1,high*.45):
            shape(c,"-8 -3 L-6 24 L7 21 L7 -3Z",SILK,1)
            mark(c,"-7 4 L6 5 M-6 10 L6 12",GREY,.8)
            shape(c,"-6 20 Q-13 20 -15 24 L-15 27 L8 27 L7 21",CREAM,1.2)
            hair(c,(-16,26,-15,29,3,27,9,27),K,2.7,1)


def _reach(c,x,y,u,v,open_palm,small=False):
    r = hypot(u-x,v-y)
    with place(c,x,y,1,degrees(atan2(v-y,u-x))):
        with place(c,r,0,.3 if small else .56):
            _fingers(c,not open_palm)
        if small:
            shape(c,f"-1 -4 Q{r/2} -7 {r} -4 L{r} 3 Q{r/2} 6 -1 4",SILK,.99)
        else:
            shade=wash(0,-12,0,12,CREAM,W,ASH)
            shape(c,f"0 -11 Q{r/2} -13 {r-2} -7 L{r} 7 Q{r/2} 10 -1 13",shade,1.35)
            shape(c,f"2 -11 Q{r*.34} -14 {r*.64} -12 L{r*.64} 11 Q4 15 -2 10",shade,1.26)
            hair(c,(r*.59,-11,r*.55,-7,r*.58,2,r*.57,11),K,2.75,1)


def _kid(c,x,y,angle,grip,high,dark,side):
    pivot = radians(angle)
    arm = 6*side*cos(pivot) - 11*sin(pivot), 6*side*sin(pivot) + 11*cos(pivot)
    _reach(c,x+arm[0],y+arm[1],*grip,False,True)
    with place(c,x,y,1,angle):
        _step(c,-1,abs(high),True)
        _step(c,1,abs(high)*1.3,True)
        shape(c,"-8 5 Q-14 12 -12 28 L11 28 Q9 17 6 4Z",SMOKE if dark else SILK,1.43)
        mark(c,"-7 6 L4 14 L8 9 M-11 20 Q0 23 10 20",ASH if dark else INK,1.1)
        _reach(c,-6*side,9,-18*side,8+high*.17,True,True)
        shape(c,"-10 -3 Q-7 -11 2 -9 Q13 -8 11 4 Q11 11 -1 10 Q-11 9 -10 -3",CREAM,1.22)
        if dark:
            mark(c,"-7 -6 Q0 -11 6 -6 L2 -1Z")
        else:
            mark(c,"-10 3 Q-16 -9 -2 -11 Q11 -12 12 0 L8 -5 L7 0 Q-1 -9 -2 -4 L-5 -2 L-6 -6Z")
        oval(c,-3,1,.94,1.43,K)
        oval(c,5,1,.94,1.43,K)
        oval(c,2,6,2.75,2.2,INK)


def _adult(c,kind,step,near,far,look,panic):
    stout = kind=="merchant"
    _step(c,-1,step*(.73 if stout else 1),heavy=stout)
    _step(c,1,step*1.13+8,heavy=stout)
    _reach(c,13,18,*far,panic)
    if stout:
        shape(c,"-14 3 Q-42 11 -38 58 Q-14 90 31 68 Q43 32 22 5 Q2 -5 -14 3",
              wash(1,2,19,61,ASH,W,CREAM),1.72)
        mark(c,"-10 5 Q-32 44 -22 71 L-13 74 Q-15 44 1 5 M18 5 Q39 36 29 69 L33 68 Q42 37 22 7")
        oval(c,14,51,1.2,1.8,K)
        with place(c,1,-3,.66,look*.65):
            _old(c,True)
    else:
        shade = wash(-30,6,26,57,SILK,W,ASH)
        shape(c,"-22 45 Q-34 69 -36 81 Q-6 93 32 79 Q27 61 22 42Z",
              GREY if kind=="mother" else shade,1.34)
        shape(c,"-10 6 C-30 7 -24 33 -26 57 Q-4 64 22 55 Q33 -6 -10 6",shade,1.43)
        mark(c,"-12 8 Q-4 14 6 24 M11 4 Q-6 29 -1 61",K,1.94)
        mark(c,"-26 52 Q0 63 24 49 L25 57 Q0 66 -27 58Z")
        if kind=="mother":
            mark(c,"-22 17 Q0 46 20 11 L21 19 Q-4 51 -25 24",SMOKE)
        with place(c,0,0,.61,look):
            _head(c,kind,.68,1 if panic else .29,.64)
    _reach(c,-14,17,*near,panic)


def _contact(adult, child, mother):
    """Aim at the near shoulder, keeping both wrists off the child's cheek."""
    x,y,s,angle = adult
    u,v,tilt = child
    a = radians(tilt)
    side = -1 if mother else 1
    # Cross the near shoulder onto the other side as the little one rolls.
    if cos(a)<0:
        side = -side
    dx,dy = 16*side,7
    grip = u+dx*cos(a)-dy*sin(a),v+dx*sin(a)+dy*cos(a)
    a = radians(angle)
    gx,gy = (grip[0]-x)/s, (grip[1]-y)/s
    return grip,(gx*cos(a)+gy*sin(a),gy*cos(a)-gx*sin(a)),side


def _pair(c,t,mother,adult,child):
    shocked = 2436<=t<2448
    turning = t>=2448
    stage = 3 if turning else 2 if shocked else int(2426<=t<2436)
    grip,held,side = _contact(adult,child,mother)
    if mother:
        step = (29,42,18,56)[stage]
        near = ((-38,45),(-22,56),(-48,18),(44,5))[stage]
        far = held
        if turning:
            near,far = held,near
    else:
        step = (31,52,22,46)[stage]
        near = held
        # The free hand stays low until the second gust lifts the sleeve.
        far = ((-71,18),(-64,33),(37,28),(-48,-27))[stage]
        if turning:
            near,far = far,held
    with place(c,*adult):
        _adult(c,"mother" if mother else "runner",step,near,far,
               -29 if shocked or turning else 3,shocked or turning)
    _kid(c,*child,grip,-33 if turning else 23,mother,side)
    with place(c,*grip,.48,adult[-1]+(180 if mother else 0)):
        _fingers(c,True)


def chase(c, n):
    """Run right, hang in the gust, reverse and leave the shopkeeper behind."""
    if n<2421 or n>=2466:
        return
    # Hold the weightless pose as the gale catches the children, then
    # allow the two parents to overtake them.
    t = max(f for f in (2421,2424,2426,2430,2432,2436,2440,2444,2448,
                        2450,2454,2457,2459,2461,2463) if f<=n)
    runner = _pose(t,(2421,129,487,.78,16),(2424,118,376,1.07,22),(2426,159,380,1.04,39),
                   (2430,198,396,1,30),(2432,194,387,1,21),
                   (2436,208,375,1.15,-9),(2444,235,370,1.1,-11),
                   (2448,221,390,1.03,6),(2450,127,378,1.05,-9),
                   (2454,87,352,1.04,-7),(2457,-7,353,1,-10),(2459,-122,332,1,-18))
    boy = _pose(t,(2421,94,547,0),(2424,96,442,11),(2426,126,449,15),
                (2430,163,449,21),(2432,170,448,-5),(2436,177,450,-8),
                (2444,207,452,-6),(2448,176,452,-26),(2450,138,436,-2),
                (2454,80,424,-12),(2457,32,413,-23),(2459,-110,422,5))
    mother = _pose(t,(2421,183,484,.81,7),(2424,185,416,.82,9),(2426,222,426,.8,12),
                   (2430,260,426,.82,10),(2432,280,419,.83,-2),(2436,289,419,.8,9),
                   (2444,326,423,.82,11),(2448,332,432,.8,-3),(2450,261,421,.82,10),
                   (2454,208,412,.84,17),(2457,112,404,.81,24),(2459,32,407,.85,18),
                   (2461,-111,409,.88,22))
    child = _pose(t,(2421,210,542,0),(2424,220,466,11),(2426,258,485,8),
                  (2430,292,477,12),(2432,324,462,-39),(2436,341,458,-25),
                  (2444,378,448,-38),(2448,381,441,131),(2450,318,448,153),
                  (2454,267,438,172),(2457,166,434,175),(2459,80,434,171))
    merchant = _pose(t,(2421,244,505,.74,6),(2424,290,444,.73,-6),(2426,325,449,.76,-4),
                     (2430,358,448,.73,-1),(2432,403,451,.76,-27),(2436,415,451,.77,-21),
                     (2444,467,445,.79,-19),(2448,493,465,.74,11),(2450,409,444,.76,-17),
                     (2454,370,443,.75,-12),(2457,285,422,.76,-16),(2459,178,418,.78,-18),
                     (2461,66,397,.76,-13),(2463,1,397,.73,-18))
    if t<2461:
        bloom(c,mother[0],mother[1]+43,138,W,185)
    bloom(c,merchant[0],merchant[1]+35,78,W,202)
    if t<2459:
        _pair(c,t,False,runner,boy)
    if t<2461:
        _pair(c,t,True,mother,child)
    with place(c,*merchant):
        step = 46 if t<2432 else 11 if t<2450 else 56
        near = (-48,59) if t<2432 or t>=2450 else (-63,36)
        far = (41,-4) if t<2432 else (41,32) if t<2450 else (65,19)
        _adult(c,"merchant",step,near,far,-27 if t>=2432 else 7,t>=2432)
