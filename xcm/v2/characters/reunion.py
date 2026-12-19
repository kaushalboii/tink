"""Thinking, finding the red paper, then raising the scrolls together."""
from math import atan2, cos, degrees, hypot, radians, sin

from xcm.engine import canvas
from xcm.engine.brush import box, key, place, twig
from .strokes import K, W, bloom, hair, mark, oval, shape, wash
from .rumour import CHARCOAL, CREAM, INK, ROSE, SILK, _beard, bun, skin, whisper

ASH = 0xA49DA2
PEACH = 0xE4BFB1


def _gaze(c,x,y,dx,angle,smile):
    with place(c,x,y,1,angle):
        shape(c,"-16 0 Q1 -11 15 -2 Q7 4 -16 0Z",W,1.2)
        oval(c,dx,0,3.8,3.3,K)
        hair(c,(-18,1,-8,-4,8,-10,16,-1),INK,3.2,2)
        bloom(c,-4,9,14,0xD67B79,39)
        hair(c,(-4,-13,-1,-16,5,-17,12,-17 if smile else -23),INK,4,2)


def _matron(c,happy=False,look=0):
    bun(c,-64,-9,.72,-15)
    shape(c,"-50 17 Q-63 -35 -9 -46 Q50 -46 62 -1 C72 33 11 55 -27 30 "
          "Q-51 36 -50 17Z",skin(),2.4)
    hair(c,(-45,21,-43,14,-36,17,-32,21),K,3.7)
    mark(c,"-49 18 Q-78 -52 -14 -58 Q51 -69 55 -13 Q8 -49 -11 -34 Q-32 -3 -49 18",INK)
    shape(c,"-56 13 Q-87 -51 -10 -65 Q54 -75 59 -16 Q27 -45 8 -45 Q-25 -30 -56 13Z",
          wash(-32,-60,23,-6,ASH,0x5A5259,W),2)
    shape(c,"-2 -43 Q-36 -41 -28 -71 L2 -62 Q12 -84 23 -65 Q55 -87 49 -51 "
          "Q38 -49 18 -55 L8 -42Z",SILK,2.5)
    mark(c,"-21 -61 L-5 -52 L-19 -54 M21 -64 L16 -51 L13 -60 M1 -61 L2 -50",K,2)
    _gaze(c,-3,2,-3 if happy else 7+look,11 if happy else 1,happy)
    _gaze(c,40,-6,1 if happy else 4+look,-17,happy)
    hair(c,(-7,-13,-11,-12,-13,-15,-17,-19),K,3,1)
    mark(c,"21 6 Q24 4 25 9",K,1.6)
    if happy:
        shape(c,"5 22 Q25 24 36 14 Q34 31 24 32 Q13 33 5 22",W,1.5)
    else:
        hair(c,(17,31,23,23,39,14,47,21),K,2.7,2)


def _tailor(c,happy=False,look=0):
    bun(c,-17,-39,.58,-17,CHARCOAL)
    shape(c,"-24 -2 Q-33 -47 5 -43 Q34 -44 32 16 Q40 52 -16 34 "
          "L-19 23 Q-43 20 -31 1Z",skin(),2)
    mark(c,"-22 10 C-46 -49 11 -51 21 -41 L7 -40 L26 -33 Q-5 -43 -16 -23 L-18 4Z",INK)
    for x in (-5,19):
        with place(c,x,-3,.58):
            _gaze(c,0,0,5+look,-12,happy)
    mark(c,"10 -3 L13 10 L9 9 M-27 10 L-22 14 M0 24 L3 33 M5 23 L8 32 "
         "M12 25 L14 32 M17 25 L17 29",K,1)
    hair(c,(-8,16,1,19,16,23,22,13 if happy else 22),K,2.2)


def _ponder(c,n):
    # Each thumb rests along the jaw. The pupils move before the heads tilt.
    with place(c,435,105,1, key(n,(2655,0),(2671,-3),(2678,-2))):
        shape(c,"-101 168 Q-90 23 -38 26 Q31 34 51 28 Q119 27 115 168",
              wash(-46,54,29,114,0xE4E1E1,ASH,SILK),3)
        shape(c,"-25 157 Q27 89 25 33 L43 36 Q33 101 3 156",W,2)
        _tailor(c,look=key(n,(2656,-5),(2661,2),(2674,1)))
        shape(c,"42 36 C82 -2 148 167 56 134 Q25 109 8 98 Q-6 90 -5 82 "
              "Q-11 79 -9 71 Q-16 67 -15 62 Q-15 58 -13 56 "
              "C-26 42 -21 32 -14 36 Q-2 44 12 47 C17 39 22 32 29 34 Q34 35 29 42 "
              "Q24 48 31 54 L33 63 Q42 68 66 71 Q64 49 42 36Z",skin(77),2.5)
        hair(c,(-13,56,-9,60,-5,63,1,65),K,2.4,1)
        hair(c,(-9,71,-6,72,-3,74,0,75),K,2.1,1)
        hair(c,(6,45,11,48,15,49,21,50),K,1.8)
        hair(c,(64,71,74,73,84,75,86,94),K,3)
        hair(c,(81,135,45,139,32,105,13,100),K,5,2)
    with place(c,203,87,1, key(n,(2655,-2),(2664,0),(2678,3))):
        shape(c,"-89 170 C-164 164 -89 13 -33 30 Q-5 42 52 32 Q93 25 131 74 "
              "L119 106 L76 199 L-61 216Z",wash(0,120,20,192,W,W,ASH),3.3)
        shape(c,"-37 33 Q-57 41 -19 117 L22 113 L42 39 Q9 58 -37 33Z",CHARCOAL,2)
        hair(c,(51,32,84,34,110,79,92,123),K,12,2)
        _matron(c,look=key(n,(2655,-6),(2659,0),(2672,1)))
        shape(c,"108 187 Q217 93 141 80 Q110 74 96 127 L65 180",skin(142),3.1)
        shape(c,"96 120 Q103 62 158 90 Q164 53 107 70 L94 83",W,2)
        hair(c,(104,84,121,73,158,63,158,86),K,4,2)
        shape(c,"-81 162 Q-78 101 -13 84 Q-4 80 -2 74 Q-4 56 -12 48 "
              "C-20 37 -3 34 8 53 Q25 36 45 27 C55 21 60 29 53 35 L42 45 "
              "Q51 47 49 55 Q55 62 50 70 C46 81 33 80 25 90 "
              "Q-23 203 -81 162Z",skin(127),2.6)
        hair(c,(42,45,40,46,36,51,32,51),K,2.1,1)
        hair(c,(49,55,47,54,42,58,39,59),K,1.9)
        hair(c,(48,71,45,72,42,72,40,73),CHARCOAL,1.6)
        hair(c,(8,53,10,56,12,60,12,66),PEACH,2.5,1)
        hair(c,(6,55,11,49,26,36,35,32),K,2.3,1)
        hair(c,(-78,162,-115,122,-27,65,-27,87),K,5,2)
        hair(c,(-70,145,-72,112,-49,95,-24,88),K,2.5)
        hair(c,(-66,39,-25,37,-39,83,-31,88),K,4)


def _maid(c):
    bun(c,-33,-18,.75)
    shape(c,"-28 -4 Q-31 -35 6 -31 Q32 -29 29 2 Q25 31 7 34 Q-34 22 -28 -4",
          skin(),1.9)
    hair(c,(-18,-21,-56,7,-13,44,-24,76),K,16)
    for i in range(7):
        x=-26+i*8
        hair(c,(x,-18,x+3,-36,x+8,-8,x+3,-6+3*sin(i)),K,6,1)
    mark(c,"-29 0 C-40 -51 29 -47 30 -8 Q7 -21 -17 -18Z")
    for x in (-6,15):
        with place(c,x,5,.48):
            _gaze(c,0,0,-4,-2,True)
    mark(c,"2 9 L4 13 M-2 19 Q6 26 12 19",K,1.4)


def _roll_sleeve(c,fold):
    # The near hand hooks the other cuff. Its movement pulls the cuff up too.
    rise=-6*fold
    with place(c,0,rise):
        shape(c,"-150 126 Q-108 67 -69 118 L-54 141 L-127 165Z",CHARCOAL,3)
        shape(c,"-137 142 Q-113 114 -79 129 C-52 157 -58 169 -33 177 "
              "Q-14 186 -14 209 L-66 222 Q-77 203 -95 192 C-118 178 -125 162 -137 142Z",
              skin(168),3)
        hair(c,(-138,143,-130,123,-97,114,-79,130),K,6,2)
        hair(c,(-29,191,-25,198,-24,207,-26,212),K,2.4)
        hair(c,(-41,194,-36,199,-36,210,-37,215),K,2.4)
    shape(c,"-7 121 C32 92 87 124 89 148 Q95 178 53 185 Q58 140 -7 121Z",CHARCOAL,3)
    with place(c,-3*fold,rise,1,-2*fold):
        shape(c,"47 166 Q34 199 -16 177 Q-38 162 -52 134 Q-54 142 -64 142 "
              "Q-71 149 -78 141 Q-83 141 -85 134 C-98 120 -83 99 -68 97 "
              "C-46 87 50 117 47 166Z",skin(157),3)
        hair(c,(-85,134,-88,127,-85,120,-79,115),K,3.1)
        hair(c,(-78,141,-80,137,-80,132,-76,127),K,2.4)
        hair(c,(-67,143,-64,140,-57,140,-53,134),K,2.9)
        hair(c,(-53,132,-49,136,-42,152,-34,158),K,2.7)
        hair(c,(14,119,27,125,39,135,38,149),K,4,2)


def _paper(c,fold):
    # The back of the roll catches the light and the far palm disappears inside.
    shape(c,"80 95 Q104 67 133 79 Q159 88 144 114 Q119 80 80 95Z",W,2.5)
    hair(c,(90,50,105,83,133,58,143,94),K,5,2)
    shape(c,"-20 152 Q5 100 36 115 C65 117 83 73 125 92 Q155 109 134 128 "
          "C110 158 57 144 15 158 Q-12 164 -20 152Z",skin(121),2.4)
    hair(c,(10,159,61,148,122,165,139,118),K,5.6,2)
    hair(c,(131,84,143,89,148,101,145,109),K,4.5,1)
    with place(c,-4*fold,-3*fold,1,-3*fold):
        mark(c,"-3 148 Q0 107 30 114 C20 124 13 139 8 158Z",INK)
        shape(c,"-45 125 C-38 98 -25 100 1 100 Q29 99 33 117 "
              "Q27 110 22 114 C-10 150 15 161 23 185 L27 228 L-44 225Z",
              wash(-46,124,26,174,0xEE9D96,0xCB474C,0xEC847D),2.2)
        hair(c,(25,112,8,124,3,147,12,163),K,3,2)
        hair(c,(-33,108,-18,102,10,99,21,106),W,3,2,105)
    # The thumb rides the lower edge, keeping the paper pinned as it feeds out.
    shape(c,"-144 111 C-126 71 -76 78 -63 124 Q-96 99 -134 133Z",W,2.5)
    hair(c,(-145,109,-141,89,-90,63,-66,111),K,5,2)
    with place(c,-2*fold,-3*fold):
        shape(c,"-133 128 C-121 104 -81 95 -67 126 Q-61 134 -56 153 "
              "Q-51 170 -35 170 C-14 167 -10 179 6 177 Q13 177 11 182 "
              "Q8 190 -7 188 C-1 196 5 199 4 209 L-48 230 "
              "C-60 190 -123 203 -133 128Z",skin(165),2.6)
        hair(c,(-133,129,-121,108,-92,99,-74,117),K,4.6,2)
        hair(c,(-7,188,-11,188,-18,184,-21,182),K,1.8)
        hair(c,(-2,198,-8,194,-13,194,-22,194),K,1.9)
        hair(c,(-33,170,-40,171,-45,170,-49,166),PEACH,2.6,1)


def _work(c,n):
    fold=key(n,(2679,0),(2686,1),(2694,.7))
    for x,y,s in ((29,115,.74),(202,106,.95)):
        with place(c,x,y,s,-19 if x<50 else 26):
            bun(c,4,-29,.85,15,0x78747B)
            shape(c,"-14 7 L-17 36 L21 42 L20 -4Z",PEACH,2)
            shape(c,"-28 11 Q-59 -38 7 -31 Q44 -24 30 9 L29 24 Q17 31 -8 27Z",
                  wash(-34,-20,18,21,CHARCOAL,K,ASH),1.8)
            hair(c,(-34,-7,-51,-26,17,-25,26,-35),CHARCOAL,6,2)
            hair(c,(-27,-14,-14,-29,2,-21,18,-30),W,3,2,83)
            oval(c,29,11,6,11,CREAM)
            hair(c,(27,6,37,-6,38,13,26,21),K,2.7,1)
            hair(c,(28,-15,26,15,16,15,12,38),K,4,1)
            shape(c,"-82 156 Q-77 5 -16 23 Q35 32 76 76 L51 157",
                  wash(-50,35,12,122,CHARCOAL,ASH,SILK),2)
            hair(c,(32,39,64,58,13,85,49,97),CHARCOAL,5)
    with place(c,431,111,.8,16):
        shape(c,"-79 194 Q-115 32 -40 26 Q73 17 91 100 L88 201",
              wash(0,40,8,145,W,ASH,W),2)
        shape(c,"22 31 Q-3 103 -80 149 L-71 169 Q-17 146 44 25Z",W,2)
        _tailor(c,True)
        shape(c,"70 65 Q117 119 58 137 L-77 133 L-68 86 Q-7 109 34 85",W,3)
        mark(c,"52 52 Q66 66 61 91 M62 87 L80 80",K,2)
    with place(c,535,100):
        shape(c,"-58 168 Q-86 28 -38 29 Q42 20 61 82 L84 186",W,2)
        shape(c,"-25 20 L15 112 L29 39 L40 43 L25 157 L-32 129 L-43 46Z",CHARCOAL,2)
        with place(c,angle=10-5*fold):
            _maid(c)
        shape(c,"-68 89 Q-54 148 12 117 Q45 88 69 143 Q36 137 13 178 L-55 187",W,3)
        hair(c,(39,112,20,113,8,147,32,149),K,3)
    with place(c,117,146,.6,6):
        shape(c,"-147 222 Q-176 37 -48 28 L34 39 Q152 25 141 216",W,4)
        with place(c,-280,-165):
            _beard(c,2600,False,working=True)
        _roll_sleeve(c,fold)
    with place(c,285,97,.79):
        shape(c,"-140 228 Q-171 18 -57 15 Q-6 40 58 23 Q121 24 147 97 L105 205",
              wash(0,70,74,178,W,W,ASH),4)
        shape(c,"-37 20 L6 65 L37 25 L56 32 L-12 147 L-32 114 L-9 92 L-54 39Z",CHARCOAL,2)
        with place(c,angle=9-4*fold):
            _matron(c,True)
        _paper(c,fold)


def reunion(c,n):
    with place(c,scale=1280/600):
        box(c,0,0,600,254,wash(0,0,600,195,W,W,0xE6E3E4,W))
        if n<2655:
            whisper(c,n)
        elif n<2679:
            _ponder(c,n)
        elif n<2697:
            _work(c,n)
        else:
            _scrolls(c,n)


def _small_face(c,i):
    """The positions in the crowd have different sight lines and hair parts."""
    if i==3:
        _matron(c,True)
        return
    if i==4:
        _tailor(c,True)
        return
    if i in (1,7):
        _maid(c)
        return
    old=i in (0,6)
    if i==5:
        for side in (-1,1):
            bun(c,side*29,-24,.45,side*22)
    elif i!=6:
        bun(c,17,-34,.49 if i!=8 else .24,-21,ASH if old else INK)
    if old:
        for j in (-1,1):
            oval(c,23*j,0,15,30,CHARCOAL)
    shape(c,"-26 5 Q-33 -34 -5 -36 Q29 -39 30 0 Q41 22 24 22 "
          "Q9 39 -19 28 Q-42 25 -26 5Z",wash(0,-33,17,22,W,PEACH if i==6 else CREAM,W),2)
    if i==5:
        mark(c,"-27 -5 Q-35 -46 6 -36 Q29 -34 29 -4 Q14 -7 2 -19 Q-10 -6 -27 -5")
    if i==2:
        mark(c,"-26 6 C-45 -42 24 -57 30 -11 Q-4 -56 -26 6 "
             "M-24 21 Q-8 35 13 26 Q8 14 1 14 Q18 10 22 21 L29 20 Q11 50 -24 26Z")
        mark(c,"-21 -13 Q-18 -24 -6 -16 Q7 -34 17 -20 Q3 -23 -6 -10 Q-17 -16 -21 -13")
    elif i==8:
        hair(c,(19,-31,5,-37,-14,-31,-1,-18),K,14,2)
    elif i==0:
        mark(c,"-17 -16 Q-10 -19 5 -16 M-13 -12 L1 -12",K,1)
        hair(c,(-4,10,-23,10,-12,35,-20,39),CHARCOAL,7)
        hair(c,(-1,10,11,7,13,33,18,31),CHARCOAL,7)
    for x in (-12,9):
        if i in (2,6):
            oval(c,x-2,0,2.2,3,K)
        else:
            hair(c,(x-6,2,x-2,-4,x+4,-4,x+6,1),K,3,1)
        if i==6:
            hair(c,(x-6,-8,x,-12,x+5,-9,x+6,-8),W,5,1)
    mark(c,"-1 4 L-4 8 L0 9",K,1.2)
    shape(c,"-9 15 Q-1 21 7 14 Q0 30 -9 15Z",W,1.2)


def _party(c,i,x,y,s,angle):
    with place(c,x,y,s):
        coat=wash(-66,45,77,110,W,SILK if i not in (0,6) else CHARCOAL,W)
        if i==3:
            coat=wash(-33,56,28,137,W,ASH,0x7E767F)
        if i in (2,3,4,6,7,8):
            for side in (-1,1):
                with place(c,side*34,91,1,-side*(14 if i!=2 else 6),flip=side<0):
                    shape(c,"-28 0 L29 0 L23 74 L-18 74 Q-31 54 -28 0Z",W,2)
                    if i in (2,4,8):
                        shape(c,"-39 0 L38 0 Q53 56 0 52 Q-39 51 -39 0",CHARCOAL,2)
                    shape(c,"-19 72 Q9 62 34 79 L-19 79Z",W,3)
                    mark(c,"-21 76 L36 78 L33 82 L-19 81")
                    hair(c,(-10,70,1,51,-7,49,-3,33),ASH,2)
        shape(c,"-59 34 Q-31 14 25 15 C84 15 64 70 84 120 Q5 137 -77 117 "
              "Q-54 77 -71 34Z",coat,2.8)
        shape(c,"-41 19 L-7 56 L28 16 L42 20 L-20 88 L-38 82 L-17 66 L-55 25Z",
              CHARCOAL if i!=4 else W,2.4)
        mark(c,"-63 76 Q-14 89 64 72 L66 82 Q3 98 -65 85Z",CHARCOAL)
        hair(c,(-4,96,10,115,27,112,52,116),K,1.5,2)
        if i in (2,3,4):
            hair(c,(-66,52,-26,39,-37,93,-62,111),K,2.5,2,117)
            hair(c,(-24,90,-8,111,9,119,20,120),W,3.3,2,126)
            hair(c,(61,84,57,100,63,113,81,119),INK,2.5,2,143)
        with place(c,angle=angle,scale=.6 if i==3 else .79 if i==4 else 1):
            _small_face(c,i)


def _sleeve(c,x,y,u,v,width,colour):
    with place(c,x,y,1,degrees(atan2(v-y,u-x))):
        d=hypot(v-y,u-x)
        c.scale(d/120,width/28)
        shape(c,"-6 -27 C27 -42 62 -8 119 -21 L121 19 Q59 42 -3 28",
              wash(0,-23,0,29,W,colour,SILK),2)
        hair(c,(84,-17,73,-13,78,17,95,24),K,3,2)
        hair(c,(84,11,75,20,52,15,41,19),CHARCOAL,2)


def _lifted(c):
    """Elbows flare so the narrow roll can sit above the bearer's face."""
    for side in (-1,1):
        with place(c,163,139,1,flip=side<0):
            shape(c,"19 16 Q29 4 27 -8 Q27 -35 15 -45 L22 -53 "
                  "C44 -40 48 1 39 20 Q26 28 19 16Z",skin(-20),1.5)
            shape(c,"22 1 Q29 5 43 -2 L44 6 Q41 13 22 11Z",ASH,1.4)
            shape(c,"16 11 Q27 17 43 11 Q42 38 19 33",W,1.6)
            hair(c,(23,6,30,10,40,4,41,2),K,1.2)


def _grip(c,x,y,a,s,hook=False):
    """The thumb stays behind the sheet. Fingers curl around its short edge."""
    with place(c,x,y,s,a):
        if hook:
            shape(c,"-12 7 C-16 0 -12 -13 0 -16 Q8 -17 12 -12 Q16 -6 10 -6 "
                  "C17 -2 14 3 10 2 Q13 7 8 8 L5 7 C8 15 -7 16 -12 7Z",
                  wash(-11,-4,8,11,ROSE,W,CREAM),1.65)
            for x,y in ((10,-6),(10,2),(5,7)):
                hair(c,(x,y,x-5,y-3,x-11,y-4,x-16,y+2),K,2,1)
        else:
            shape(c,"-14 6 C-20 -2 -8 -17 4 -14 Q16 -13 13 -8 L10 -6 "
                  "C18 -4 15 1 11 1 Q16 6 8 8 L5 8 C5 13 -8 16 -14 6Z",
                  wash(-11,14,8,-10,ROSE,CREAM,W),1.7)
            hair(c,(10,-6,7,-7,0,-9,-5,-7),K,1.9)
            hair(c,(11,1,7,0,3,-2,-6,0),K,2.1,1)
            hair(c,(5,8,3,6,-3,4,-9,6),K,1.8)


def _scroll(c,text,a,b,w,curve=0,rolled=False):
    """Only the exposed characters are visible between the rolled edges."""
    from ..lettering.couplets import glyph
    x,y=a
    u,v=b
    angle=degrees(atan2(v-y,u-x))
    d=hypot(v-y,u-x)
    with place(c,x,y,1,angle):
        h=w/2
        paper=wash(0,-h,0,h,0xC45155,0xEC9690,0xD65756)
        shape(c,f"0 {-h} Q{d/2} {2*curve-h} {d} {-h} L{d} {h} "
              f"Q{d/2} {2*curve+h} 0 {h}Z",paper,1.7)
        if rolled:
            for side in (0,d):
                with place(c,side,0,w/36):
                    shape(c,"-5 -21 Q1 -24 6 -21 L6 21 Q0 23 -5 21Z",
                          wash(-5,0,6,0,0xBD3D40,0xF6ACA3,0xDD6D66),1.3)
            first=(len(text)-1)//2
            text=text[first:first+(2 if d>1.7*w else 1)]
        for j,ch in enumerate(text):
            t=(j+1)/(len(text)+1)
            tilt=degrees(atan2(4*curve*(1-2*t),d))
            with place(c,t*d,4*t*(1-t)*curve,1,tilt-(90 if angle>40 else 0)):
                c.drawPath(glyph(ch,min(w*.85,d/(len(text)+(.65 if rolled else 1)))),
                           canvas.Paint(Color=canvas.ColorBLACK))
    _grip(c,x,y,angle+6,w/48,hook=True)
    _grip(c,u,v,angle+169,w/48)


def _square(c,x,y,s,angle,ch,shoulders,width):
    """Both wrists follow the opposite corners, even when the sign is tilted."""
    from ..lettering.couplets import glyph
    for (u,v),end in zip(shoulders,(-1,1)):
        dx=34*s*end*sin(radians(angle))
        dy=34*s*end*cos(radians(angle))
        _sleeve(c,u,v,x-dx,y+dy,width,ASH if ch=="福" else W)
    with place(c,x,y,s,angle):
        shape(c,"-28 0 L0 -36 L29 0 L0 36Z",wash(-23,0,26,0,0xC24449,0xED9293,0xC84B52),1.8)
        c.drawPath(glyph(ch,34),canvas.Paint(Color=canvas.ColorBLACK))
        _grip(c,0,-33,89,.55,hook=True)
        _grip(c,0,32,-86,.56)


def _lantern(c,x,y,angle):
    with place(c,x,y,1,angle):
        for i in range(5):
            hair(c,(0,12,2*i,33,5*i,32,12+5*i,39-2*i),0x81593C,2,1)
        shape(c,"-3 -19 C-35 -18 -29 18 1 18 C36 19 31 -22 -3 -19",
              wash(-26,0,23,1,0xB9313A,0xF98F87,0xD85F61),1.3)
        mark(c,"-1 -17 Q-13 3 -2 16 M3 -18 Q20 1 3 16",0xB8313C,.8)
        for dy in (-18,17):
            oval(c,0,dy,7,2,0xE6C589)


def _scrolls(c,n):
    # Hold the preparation across four exposures, then snap open together.
    rolled=n<2701
    unfurl=key(n,(2700,0),(2701,.87),(2703,1),(2706,.985),(2711,1))
    # The scrolls are already open for two exposures when the camera punches
    # in. Let the lantern and feet leave the field, then settle back wider.
    zoom=key(n,(2697,.74),(2700,.75),(2701,.85),(2702,.91),(2703,1.31),
             (2704,1.26),(2705,1.13),(2707,1.075),(2737,1.075),(2746,1.24))
    lift=key(n,(2697,24),(2702,20),(2703,-10),(2704,-4),(2706,3),(2736,0),(2742,93),(2747,176))
    pan=key(n,(2697,325),(2700,325),(2702,318),(2703,305),(2705,312),(2737,313),(2746,331))
    with place(c,pan,140+lift,.956*zoom):
        c.translate(-300,-141)
        for j in range(28):
            a=j*2.39
            x,y=cos(a),sin(a)
            twig(c,[(310+118*x,151+49*y),(300+212*x,145+52*y),(300+315*x,108+116*y)],
                 15,0xF8A547,j,23*unfurl,4)
        for j in range(14):
            bloom(c,66+33*j,247,31+17*sin(j*7),CHARCOAL,82)
        # Back row. The two short strips bend away from the long couplet.
        _party(c,5,339,44,.41,16)
        _party(c,7,421,98,.51,17)
        # The lantern bearer leans over the far shoulder of the front row.
        shape(c,"101 135 L91 163 Q114 174 138 165 L126 128",
              wash(101,134,108,166,SILK,ASH,CHARCOAL),1.4)
        _party(c,5,110,99,.36,-18)
        _party(c,6,108,176,.43,-19)
        e=1-unfurl
        left=(125+23*e,52-8*e)
        right=(204-33*e,38+3*e)
        _sleeve(c,158,103,*left,12,ASH)
        _sleeve(c,184,98,*right,11,SILK)
        _party(c,1,169,72,.47,-26)
        _scroll(c,"一家和睦",left,right,18,-4*unfurl,rolled)
        _party(c,0,211,55,.49,-22)
        _square(c,249,29+20*e,.68,32,"福",((232,83),(224,90)),10)
        _square(c,468,116,.62,21,"福",((441,118),(435,147)),10)
        _square(c,75,188,.58,-25,"福",((100,198),(105,206)),9)
        _lantern(c,378,32,-27)
        shape(c,"346 66 Q349 45 355 25 L364 28 Q362 52 354 76",W,1.5)
        _grip(c,360,24,31,.43,hook=True)
        sway=6*sin(.24*(n-2699))
        # The rear bearer has a hand free for the lantern.
        _sleeve(c,120,121,101,112+sway,11,SILK)
        _lantern(c,84,120+sway,17+sway)
        _grip(c,102,112+sway,139,.52)
        _party(c,2,163,139,.64,-22)
        _party(c,4,358,90,.87,14)
        _party(c,3,241,105,.81,-13)
        left=(119+25*e,143-53*e)
        right=(209-27*e,82+8*e)
        if rolled:
            _lifted(c)
        else:
            _sleeve(c,147,160,*left,13,W)
            _sleeve(c,189,155,*right,11,SILK)
        _scroll(c,"四季平安",left,right,22,-12*unfurl,rolled)
        high=(290+40*e,14+97*e)
        low=(383-7*e,181-25*e)
        _sleeve(c,332,112,*high,18,CREAM)
        _sleeve(c,397,115,*low,19,CREAM)
        _scroll(c,"八方福瑞进门庭",high,low,37,4,rolled)
        near=(193+29*e,170-3*e)
        far=(326-63*e,61+99*e)
        _sleeve(c,213,161,*near,16,W)
        _sleeve(c,290,145,*far,16,W)
        _scroll(c,"五路财神相照应",far,near,35,-14+10*e,rolled)
        _party(c,8,430,179,.36,14)
        _square(c,479,197,.58,23,"喜",((440,196),(432,205)),8)
        # A rose wash rises through the crowd before the first yellow streams.
        glow=key(n,(2710,0),(2718,.49),(2722,1),(2728,.55),(2734,0))
        if glow:
            for j in range(39):
                x=92+(j*131)%396
                y=42+(j*43)%174-(n-2722)*6
                colour=(0xFFF098,0xFFB094,0xF4A8D1,0xBCF7DC)[j%4]
                with place(c,x,y,.83+.3*sin(j*1.6),-46+87*sin(j*2)):
                    bloom(c,0,0,36,colour,139*glow)
                    hair(c,(-22,18,-14,-6,6,-29,27,-40),colour,35,2,223*glow)
            bloom(c,282,58,137,0xFF90BE,94*glow)
            bloom(c,237,151,154,0xFFF78C,89*glow)
        for j in range(27):
            age=n-(2718+j%13)
            if age<=0:
                continue
            t=age/18
            x=72+(j*127)%440+27*sin(4*j)*t
            y=271-(162+52*cos(j*2))*t*t
            tilt=15*sin(9*j)+20*(x-300)/300
            alpha=key(age,(0,0),(7,1),(18,.85),(26,.30))
            with place(c,x,y,.77+.3*sin(j),tilt):
                bloom(c,0,0,77,0xFFCB46,111*alpha)
                hair(c,(0,-46,-7,-31,-5,11,2,86),0xFFB53F,25,2,179*alpha)
                hair(c,(1,-51,-5,-33,1,-16,-7,12),0xFFEB95,16,1,238*alpha)
                oval(c,1,-42,5,8,0xFFF8D4,179*alpha)
