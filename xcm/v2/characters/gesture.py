"""The healing shot's shoulder, elbow, cuff and articulated hand."""

from dataclasses import dataclass

from xcm.engine.brush import ease, place
from .strokes import K, W, hair, mark, mix, shape, wash


@dataclass(frozen=True)
class Reach:
    # Body coordinates. The wrist is the midpoint of the cuff's curved lip.
    wrist: tuple[float, float]
    elbow: tuple[float, float]
    roll: float
    grip: float
    shrug: float
    lift: bool = False
    palms: bool = False


def _fingers(c, grip, skin):
    # As the hand turns away, the thumb disappears behind the index finger.
    # Each row runs from the web on the left over the tip to the next web.
    fold = ease(grip*1.53)
    with place(c, 43-28*fold, -29, 1, 18-37*fold):
        shape(c,"-18 3 Q-4 -28 3 -45 C16 -65 21 -55 18 -43 "
              "Q16 -28 14 -13 Q13 -4 3 9Z",skin,2.6)
        hair(c,(4,-44,4,-37,10,-34,14,-33),K,1.6,1)
    # A second glimpse of the folded thumb beyond the first knuckle.
    if grip>.55:
        with place(c,-38,-41,ease((grip-.55)/.45)):
            shape(c,"-9 19 C-35 -2 -38 -15 -34 -21 L-13 -42 "
                  "Q0 -55 9 -39 L10 2Z",skin,3.2)
            hair(c,(-31,-17,-33,-12,-27,1,-15,4),K,4,2)
    open_rows = (
        (-57,-46,-56,-61,-52,-74,-47,-99,-41,-114,-35,-108,-30,-102,-37,-82,-32,-66),
        (-25,-86,-22,-104,-11,-120,-1,-139,9,-149,13,-140,17,-129,-8,-93,-6,-66),
        (6,-82,7,-92,20,-108,29,-120,39,-122,39,-111,39,-100,19,-72,19,-55),
        (29,-65,33,-77,43,-86,53,-95,59,-90,56,-78,51,-59,54,-39,52,-25),
    )
    bent_rows = (
        (-57,-42,-54,-62,-47,-75,-41,-90,-25,-100,-17,-86,-15,-84,-14,-82,-14,-81),
        (-9,-92,-3,-97,5,-97,12,-97,16,-93,18,-85,19,-81,19,-80,20,-79),
        (26,-82,34,-84,41,-80,46,-78,47,-74,48,-68,48,-65,48,-63,49,-62),
        (58,-63,63,-57,64,-49,65,-37,69,-23,64,-14,59,-4,52,4,44,11),
    )
    start = -30-2*grip
    outline = f"-40 12 Q-61 -11 -56 {start}"
    seams = []
    for i, (a,b) in enumerate(zip(open_rows,bent_rows)):
        u = ease((grip-.045*i)/.865)
        row = [round(j+(k-j)*u,2) for j,k in zip(a,b)]
        outline += "".join(" C"+" ".join(map(str,row[j:j+6])) for j in (0,6,12))
        if i<3:
            seams.append(row[-2:])
    shape(c,outline+" Q45 8 35 18 Q-1 3 -40 12Z",skin,2.8)
    hair(c,(-41,11,-57,-4,-62,-19,-52,-55),K,4.8,2)
    for i, (x,y) in enumerate(seams):
        end = (-25,-1,26)[i]*(1-grip)+(-14,18,52)[i]*grip
        base = (-26,-31,-26)[i]-grip*3
        hair(c,(end,base,x-6,y+19,x-1,y+13,x,y-2),K,4.6,2)
    hair(c,(-49,-52,-45,-43,-40,-42,-31,-43),K,2,1,127*(1-grip))
    hair(c,(43,-38,47,-30,59,-24,46,0),K,2,1,110*grip)


def _open(c, skin, inward):
    # Two distinct drawings. In both the thumb is behind the palm.
    if inward>.5:
        shape(c,"-22 3 Q-36 -23 -40 -55 Q-48 -97 -60 -132 "
              "C-63 -143 -52 -141 -46 -131 Q-29 -105 -23 -78 "
              "Q-25 -113 -28 -121 C-27 -130 -18 -126 -14 -115 "
              "Q-1 -89 -4 -60 Q5 -71 8 -87 C13 -104 24 -95 23 -79 "
              "Q21 -62 16 -51 C33 -83 44 -66 38 -52 Q23 -24 22 7 "
              "Q22 39 -8 53 L-22 25Z",skin,3)
        hair(c,(-23,-80,-21,-71,-23,-61,-33,-46),K,3.4,2)
        hair(c,(-4,-62,-7,-45,-11,-43,-14,-38),K,4,2)
        hair(c,(15,-51,11,-39,7,-33,9,-20),K,3,2)
        hair(c,(-34,-46,-24,-43,-15,-43,-14,-38),K,1.5,1,162)
    else:
        shape(c,"-22 12 Q-37 -16 -52 -36 Q-60 -52 -61 -85 "
              "C-61 -104 -48 -98 -44 -79 L-34 -60 "
              "Q-39 -98 -39 -126 C-33 -137 -21 -123 -18 -111 "
              "Q-14 -99 -12 -69 Q-8 -110 -5 -123 C0 -136 10 -121 12 -110 "
              "Q16 -93 11 -63 Q20 -73 23 -93 C29 -115 41 -100 41 -84 "
              "Q39 -58 29 -37 Q23 -23 26 8 Q-4 34 -22 12Z",skin,3)
        hair(c,(-34,-61,-34,-47,-28,-41,-28,-24),K,3.8,2)
        hair(c,(-12,-74,-11,-56,-11,-41,-14,-27),K,4.1,2)
        hair(c,(11,-66,8,-51,4,-42,9,-27),K,4.4,2)
        hair(c,(-59,-84,-58,-54,-55,-45,-42,-26),K,3.7,2)


def _prayer(c, skin):
    # One seam along the centre and stepped overlaps down the outer edge.
    shape(c,"0 11 L0 -129 C1 -148 12 -150 12 -128 L13 -116 "
          "Q19 -113 19 -99 Q20 -69 28 -45 Q34 -31 30 -20 L31 9Z",skin,2.1)
    mark(c,"0 -114 Q5 -134 12 -128 Q17 -123 18 -98 L24 -49 "
         "Q14 -64 11 -91 L0 -76Z",skin)
    mark(c,"0 -114 Q5 -134 12 -128 Q17 -123 18 -98",K,1.9)
    hair(c,(19,-50,16,-61,14,-77,13,-105),K,2.3,1)
    mark(c,"0 -63 C0 -96 11 -113 12 -78 Q13 -42 15 -38 L15 8 L0 8Z",skin)
    mark(c,"0 -63 C0 -96 11 -113 12 -78",K,1.9)
    hair(c,(16,-30,12,-40,12,-61,12,-80),K,2.4,1)
    hair(c,(28,-36,26,-28,23,-14,25,11),K,2.3,2)
    hair(c,(0,13,0,-46,0,-112,0,-136),K,1.3,1)


def costume(c, reach, shade):
    skin = wash(0,88,0,320,mix(W,0xBEAFB1,shade),mix(0xFAEFEB,0xCEC5C5,shade))
    silk = wash(0,124,0,361,mix(W,0xC5BFBE,shade),mix(0xCFD5D7,0xA5A3A7,shade),0x868C91)
    # The two shoulders pull differently until the hands meet.
    shape(c,"-42 58 L-45 153 Q-56 173 -165 168 L-118 375 L128 375 "
          "L158 164 Q45 166 46 146 L39 59Z",silk,2)
    for side in (-1,1):
        with place(c,flip=side<0):
            tension = reach.shrug if side < 0 or reach.lift else 0
            y = 132-13*tension
            mark(c,"1 189 Q-2 155 44 131 L51 156 Q41 186 1 189",0x5C575D)
            if side < 0:
                hair(c, (8,206,29,200,37,193,50,173),K,3.2,1)
            # The inner sleeve and upper arm sit behind the folded epaulet.
            ex,ey = reach.elbow
            ex = abs(ex)
            if side>0 and not reach.lift:
                ex,ey=202,380
            shape(c,f"155 180 Q{ex} 198 {ex+34} {ey} "
                  f"Q{ex+9} {ey+52} {ex-35} {ey+9} L125 242Z",skin,3)
            mark(c,f"48 151 Q124 {200-25*tension} 210 {y} Q235 {y+35} 185 214 "
                 "L175 203 Q145 288 51 268Z",silk)
            hair(c,(53,154,123,204-32*tension,178,y+21,211,y),K,2.4,1)
            hair(c,(211,y,233,y+29,207,188,186,215),K,4,2)
            hair(c,(211,y,148,y+33,188,273,60,269),K,11,2)
            hair(c,(66,166,78,200,62,260-7*tension,34,283),K,2.2,1,175)
            hair(c,(82,167,71,225,59,248,48,309),0x686167,2.5,1,124)
            mark(c,f"148 {y+26} Q109 185 130 207 Q125 234 84 251 "
                 f"Q137 229 134 202 Q120 186 148 {y+26}",0x797279,a=187)
    mark(c,"-4 280 Q-36 252 -34 303 L3 339 L34 298 Q31 264 4 278Z",W,a=155)


def hands(c, reach, shade):
    skin = mix(0xFFFAF5,0xC3B9B9,shade)
    x,y = reach.wrist
    ex,ey = reach.elbow
    for side in ((-1,1) if reach.lift else (-1,)):
        with place(c,flip=side>0):
            # Keep forearm thickness across the two orientations of the elbow.
            if reach.palms:
                shape(c,"-292 299 Q-242 236 -178 252 Q-40 284 -24 242 "
                      "L-7 282 L-5 353 Q-136 355 -292 299Z",
                      wash(-165,237,-184,317,0x4E454E,K),3)
                hair(c,(-194,250,-232,262,-236,276,-247,285),W,3,2)
                with place(c,x,y+4,flip=True):
                    _prayer(c,skin)
                continue
            inward = ease((x+302)/185) if reach.lift else 0
            cloth = wash(x-47,y,x+4,y+94,0x52494D,0x201C22,0x0D0B11)
            if reach.lift:
                with place(c,x,y):
                    with place(c,angle=reach.roll):
                        _open(c,skin,inward)
                    if inward>.5:
                        shape(c,"-150 137 Q-130 199 -66 171 "
                              "C-39 115 3 68 -6 33 Q-13 -19 -29 -29 "
                              "C-9 32 -66 43 -150 137Z",
                              wash(-26,-28,-57,83,0x868088,0x352F37,K),3.4)
                        hair(c,(-25,-19,-12,26,-42,37,-59,57),0xCCC1C1,4,2,156)
                        hair(c,(-7,32,2,63,-33,105,-38,116),K,4,1)
                    else:
                        shape(c,"22 239 Q66 290 105 240 "
                              "C69 159 92 22 23 2 Q-30 -20 -18 16 "
                              "C25 75 -1 114 22 239Z",
                              wash(-18,2,30,96,0x79737B,0x2F2932,K),3.3)
                        hair(c,(-16,13,18,44,11,67,13,114),0x827C84,4,2)
                        hair(c,(-14,0,-11,-7,8,-3,24,4),0xD6CAC9,2.7,1,173)
                continue
            shape(c,f"{ex-40} {ey} Q{ex-37} {ey+49} {ex+42} {ey} "
                  f"Q{ex+44} {y+83} {x+39} {y} L{x-39} {y} "
                  f"Q{x-49} {y+72} {ex-40} {ey}Z",cloth,3)
            hair(c,(ex-28,ey,ex-22,ey-14,x-42,y+52,x-23,y+3),0x635D64,6,2,136)
            with place(c,x,y,1,reach.roll):
                _fingers(c,reach.grip,skin)
                mark(c,"-42 9 Q-26 -17 37 0 L39 20 Q-12 17 -38 25Z",
                     wash(-36,2,33,7,0x4E484F,0x161319))
                hair(c,(-42,10,-34,-10,0,-10,38,1),K,4.2,2)
