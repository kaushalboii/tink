"""Nian's human head. Angles turn the skull, pitch lowers the features."""

from math import sin
from xcm.engine.brush import place, ease
from .strokes import K, W, RED, hair, mark, mix, oval, path, wash
from .silk import lock

IRIS_X = 47
IRIS_R = 11.2


def _eye(c, blink, gaze, look, fierce, brow, focus, side, shade):
    # From the tear duct to the temple. Both lids meet on the same curved seam.
    shut = blink
    inner = 10 - 2*shut + 4*fierce
    upper = -18 + 24*shut + 13*fierce*(1-shut)
    corner = -31 + 10*shut
    lower = 19 - 10*shut - 4*fierce*(1-shut)
    a = -18 + 27*shut + 11*fierce*(1-shut)
    b = -10 + 20*shut + 6*fierce*(1-shut)
    top = (f"23 {inner} C40 {upper} 50 {a} 67 {a} "
           f"Q85 {a} 94 {corner}")
    outline = top + f" C87 {lower} 53 {lower} 23 {inner}Z"
    if shut < .999:
        mark(c, outline, mix(W, 0xD3CDD0, shade))
        c.save()
        c.clipPath(path(outline), doAntiAlias=True)
        x = IRIS_X + (3 if side > 0 else 0) + gaze*14 - focus*6
        y = look*9
        r = IRIS_R - fierce*1.3
        oval(c, x, y, r, r, wash(x, y-r, x+2, y+r, 0x635F67, 0x918D91, 0x797478))
        for i, arc in enumerate((
                (-.95,.4,-1.28,-.23,-.57,-1.3,.12,-.92),
                (.74,-.68,1.33,.02,.85,.84,.27,.96),
                (-.83,-.47,-1.36,.25,-.66,1.14,.13,.97))):
            with place(c, x, y, r):
                hair(c, arc, K, .16 if i else .1, 2)
        oval(c, x, y, r, r, K, 185, w=.74)
        oval(c, x, y, 3.5+fierce, 3.9+fierce, K)
        oval(c, x-1.8*side, y-2.7, .72, .86, W, 155)
        c.restore()
        hair(c, (93,corner,87,12,64,21,39,14), K, 3.2, 1, 255*(1-shut))
        mark(c, f"94 {corner} Q95 2 74 14 Q89 5 91 -18Z", RED, a=235*(1-shut))
    # The red paint follows the crease, even when the white disappears.
    if shut < .999:
        mark(c, f"28 {b+2} C41 {a-22} 78 {a-2} 96 {corner-4} "
             f"Q78 {a+7} 61 {a+2} Q42 {a-2} 28 {b+2}", RED, a=255*(1-shut))
        mark(c, top + f" L101 {corner-8} C85 {a+15} 49 {a-10} 25 {inner} "
             f"L21 {inner+1}Z", K, a=255*(1-shut))
        hair(c,(27,b+2,38,a-9,49,a-13,58,a-13),K,2.1,1,255*(1-shut))
        hair(c,(88,corner+7,74,a+6,44,a-7,23,inner),K,6.8,1,255*(1-shut))
    if shut:
        mark(c, "22 11 C52 -3 58 17 95 -19 Q82 21 22 11",RED,a=255*shut)
        mark(c, "20 12 C43 3 66 23 95 -20 Q85 11 62 13 Q49 15 20 12",K,a=255*shut)
        hair(c,(23,6,29,-8,37,-11,46,-15),K,1.7,1,220*shut)
        hair(c,(26,10,55,7,74,18,99,-25),K,2,1,255*shut)
    with place(c, 13, -19 - 11*brow + fierce*10, 1, 12*brow + 2*fierce):
        mark(c, "0 0 C7 -18 39 -32 74 -40 C48 -32 10 6 0 0")
        hair(c, (3,-3,24,-23,44,-31,78,-41), K, 2.8, 2)
        hair(c, (3,-2,30,-8,34,-30,58,-33), K, 1.2, 1)


def _ear(c, t, side, wind, skin, length):
    with place(c, flip=side < 0):
        c.translate(-28*(1-length),0)
        c.scale(length, 1)
        mark(c, "80 17 Q109 -19 158 -36 C134 -10 137 30 84 50Z", skin)
        hair(c, (92,3,115,-24,132,-24,161,-38), K, 3.9, 2)
        hair(c, (154,-32,136,-10,137,31,82,50), K, 2.2, 1)
        mark(c, "105 19 Q111 6 143 -23 Q128 -14 116 2 Q134 -1 111 23 Q127 0 115 6Z")
        with place(c, 94, 43, 1, 8+side*4*sin(3*t)-32*wind):
            hair(c, (0,-4,-6,14,-3,25,0,49), 0x39333C, 1.5)
            oval(c, 0, 50, 10.6, 11, 0x9B2531)
            oval(c, -1, 48, 8.4, 8.8, RED, 120)


def _mouth(c, mouth, smile, shade):
    # Keep a broken ink seam as she exhales. The two corners lead the smile.
    with place(c, 0, 0, 1+smile*.42):
        y = 1-4*smile
        if mouth > .02:
            c.save()
            c.scale(1, mouth)
            mark(c, "-19 1 Q-14 -7 5 -5 Q20 -4 18 4 L-17 4Z", mix(W,0xD8D3D4,shade))
            mark(c, "-18 5 Q-25 -2 -3 -6 Q-26 2 -6 4 M17 5 Q24 -2 4 -6 Q24 3 6 3")
            hair(c, (-17,4,-8,3,12,4,18,4), K, 2)
            c.restore()
        for side in (-1, 1):
            with place(c, flip=side<0):
                hair(c, (19,y,17,y+1,9,1,0,1), K, 2.6, 1, 255*(1-mouth))
                oval(c, 18, y-.5, 1.4, 1.8, K, 255*smile)


def _oblique(c,t,yaw,skin,rim,sheen,wind,blink,gaze,look,brow,focus,shade,smile,mouth,scars,prayer):
    """Turn around the cheekbone. The nose breaks the contour only near profile."""
    p = ease((yaw-.39)/.61)
    profile = ease((yaw-.65)/.31)
    bridge = 101*yaw-9*p
    chin = 81*yaw - (14-12*p if prayer else 0)
    part = 67*yaw
    ear = 53*yaw+17*p
    if yaw < .6:
        with place(c,22 if prayer else 15,0):
            _ear(c,t,1,wind,skin,1-.57*yaw)
    # Forehead, nasal bridge, tip, lips and jaw form one continuous silhouette.
    edge = 101-7*profile - (10*(1-profile) if prayer else 0)
    tip = edge+14*profile
    outline = (f"{part} -141 Q{125-14*p} -89 {edge} 1 Q{edge-4} 22 {tip} 39 "
               f"Q{tip+2} 43 {edge+1} 47 L{edge-3} 62 L{edge-2} 69 "
               f"Q{edge-11} 77 {edge-8} 86 Q{edge-7} 96 {chin+14-6*p} 113 "
               f"Q{chin} 124 {chin-17} 116 C{chin-60} 94 {-79+ear*.67} 81 "
               f"{-98+ear*.45} -3 Q-93 -97 {part} -141Z")
    mark(c,outline,skin)
    if prayer:
        hair(c,(edge,2,edge+2,72,edge-2,86,chin+10,117),K,2.4,2,209*(1-profile))
    else:
        hair(c,(edge,-17,edge+2,66,edge-8,84,chin+8,119),K,2.9,2,212*(1-profile))
    mark(c,f"{edge} -28 Q{edge} -6 {edge} 1 Q{edge-4} 22 {tip} 39 "
         f"Q{tip+2} 43 {edge+1} 47 L{edge-3} 62 L{edge-2} 69 "
         f"Q{edge-11} 77 {edge-8} 86 Q{edge-7} 96 {chin+8} 113",K,2,248*profile)
    hair(c,(chin-43,102,chin-14,119,chin+2,130,chin+17-7*p,109),K,3.6,2)
    if not prayer:
        hair(c,(-91+ear*.51,17,-72+ear*.42,63,-63+ear*.7,70,chin-28,108),K,2.8,1,220*(1-p))
    with place(c,bridge-1,4):
        c.scale(1-.7*yaw,1)
        mark(c,"0 -99 C19 -73 6 -71 0 -22 C-6 -67 -18 -78 0 -99",
             wash(0,-90,0,-15,0xDE7969,RED,0xD14443))
    # The lower lash and red crease must share the same foreshortening.
    with place(c,bridge-6*profile-(5*p if prayer else 0),6 if prayer else 0,flip=True):
        c.scale(1-.18*yaw-.35*profile,1)
        if prayer:
            mark(c,"27 9 C54 -3 68 12 97 -26 C89 6 68 20 27 9",RED,a=110)
            hair(c,(39,7,73,10,79,3,96,-23),RED,13,2,87)
        _eye(c,blink,-gaze*.71,look,0,brow,focus,-1,shade)
    if yaw < .88:
        with place(c,bridge-4,8 if prayer else 1):
            c.scale((1-yaw)*1.04,.97)
            if prayer:
                mark(c,"27 9 C54 -3 68 12 97 -26 C89 6 68 20 27 9",RED,a=142)
            _eye(c,blink,gaze*.4,look,0,brow,focus,1,shade)
    hair(c,(bridge,7,bridge-1,1,bridge-3,-8,bridge+3,-20),K,2.3,2)
    mark(c,f"{bridge+2} 39 Q{bridge+3} 45 {bridge-5} 49 Q{bridge-5} 41 {bridge+2} 39",
         K,a=255*(1-profile))
    with place(c,bridge*.93-(9 if prayer else 0),71-5*p+(6 if prayer else 0)):
        c.scale(1-.58*yaw,1)
        _mouth(c,mouth,smile,shade)
    if scars:
        with place(c,ear*.5,0):
            mark(c,"-83 31 L-53 22 M-86 38 L-65 28 M8 81 L17 85 M19 79 L29 82",K,1.7,170)
    # As the far temple rolls out of view the crown falls forward over it.
    mark(c,f"{part} -141 Q{part-34} -96 {-95+ear*.57} -24 L-135 37 "
         f"Q-211 -176 -27 -207 Q105 -242 147 -93 L130 -51 Q116 -93 {part} -141",rim)
    for j in range(4):
        hair(c,(part,-141,-9,-132+j*16,-115,-51+j*12,-126,-7+j*23),rim,42,2)
        hair(c,(part,-149,-34,-129+j*16,-105,-56+j*12,-121,-18+j*23),sheen,12,2,132)
    if prayer:
        hair(c,(part,-135,part-46,-84,-89+ear,-83,-95+ear,-4),rim,22,2)
    hair(c,(part-7,-141,121,-220,189,-88,127,-7),rim,75,2)
    hair(c,(part-6,-152,123,-194,169,-99,142,-45),sheen,15,2,168)
    hair(c,(part+1,-144,115,-108,147,-58,99+14*p,39),rim,23,2)
    hair(c,(part+8,-126,117,-75,100,32,179,17),rim,14,2,250*p)
    with place(c,ear-(3 if prayer else 0),-6*yaw+(9 if prayer else 0),1,4*yaw):
        _ear(c,t,-1,wind,skin,1)
    if prayer:
        hair(c,(part-4,-141,part+27,-45,-136+ear*.83,11,-103+ear,101),rim,3.1,2,202)
        hair(c,(part-8,-137,part-69,-83,-111+ear,-62,-103+ear,16),sheen,10,2,95)
    else:
        hair(c,(part-4,-141,part-22,-48,-135+ear*.83,-8,-95+ear,92),rim,3.9,2)
    hair(c,(-106+ear,18,-123+ear,55,-91+ear,91,-98+ear,111),W,2,1,135)
    hair(c,(part,-147,-15,-218,-104,-118,-158,-77),sheen,28,2,153)
    hair(c,(part,-151,5,-216,-157,-61,-159,26),rim,21,2)
    hair(c,(part,-154,24,-245,-91,-124,-91,-130),sheen,9,2,220)
    if prayer and yaw < .65:
        hair(c,(part+4,-134,116,-63,105,21,64,58),rim,3.3,2,199)
    elif not prayer:
        hair(c,(part,-133,109,-64,88,27,67,45),rim,3.2,2,218*(1-profile))


def face(c, t, *, blink=0, gaze=0, look=0, glow=0, scars=0, smile=0, fierce=0,
         mouth=0, wind=0, yaw=0, pitch=0, brow=0, focus=0, shade=0, prayer=False):
    """Yaw ranges from left profile (-1) to right profile (1)."""
    if yaw < 0:
        gaze = -gaze
    with place(c, flip=yaw < 0):
        turn = abs(yaw)
        rim = mix(0x08070C, 0xFDF6D6, glow)
        sheen = mix(0x514F57, 0xF6ADDB, glow)
        skin = wash(0,-112,0,103,mix(W,0xD7CDD0,shade),mix(0xF2E4E0,0xABA0A3,shade),
                    mix(0xF9EEEB,0xC9BFC0,shade),mix(W,0xD6D1D4,shade))
        oval(c, 0,-58,148,143,rim)
        if turn >= .34:
            _oblique(c,t,turn,skin,rim,sheen,wind,blink,gaze,look,brow,focus,shade,smile,mouth,scars,prayer)
            return
        _ear(c, t, 1, wind, skin, 1-.75*turn)
        _ear(c, t, -1, wind, skin, 1-.53*turn)
        chin = turn*71
        bridge = turn*91
        part = 54*turn
        bottom = 120-8*pitch
        # Bring the same cheek into the pullback and the clasp. The
        # cheekbone stays under the outer corner of the open eye.
        outline = (f"{part} -136 Q{116+16*turn} -78 {97+7*turn} 6 "
                   f"C{88+12*turn} 56 {69+25*turn} 78 {chin+21} {bottom-10} "
                   f"Q{chin} {bottom+10} {chin-21} {bottom-10} "
                   f"C{chin-67} 79 -86 56 -97 2 Q-116 -63 {part} -136Z")
        mark(c, outline, skin)
        for side in (-1, 1):
            with place(c, flip=side<0):
                hair(c,(91,29,79,65,63,80,29+side*chin,bottom-16),K,3.2,2,225)
        hair(c,(chin-24,bottom-11,chin-4,bottom+4,chin+7,bottom+3,chin+23,bottom-11),
             K, 4-1.4*prayer, 2, 247-36*prayer)
        with place(c, bridge, 0):
            mark(c, "-7 41 Q-13 44 -2 55 Q-6 43 -7 41", K)
            hair(c, (-10,-17,-6,-14,-5,-4,-5,6), K, 2.1, 1)
            if fierce:
                hair(c, (12,-19,9,-17,5,-3,4,4), K, 2.4, 1, 255*fierce)
        with place(c, 80*turn, 8*pitch):
            c.scale(1-.43*turn,1-.08*pitch)
            mark(c,"0 -90 C18 -76 6 -70 0 -18 C-4 -61 -19 -75 0 -90",
                 wash(0,-90,0,-18,0xDE7969,RED,0xCD4346))
            hair(c, (-3,-86,-14,-76,-3,-51,0,-15), RED, 5, 2, 90)
        if scars and turn < .52:
            mark(c,"-91 49 Q-79 40 -49 29 M-87 53 L-66 37 M57 30 L87 21 "
                 "M63 34 L77 32 M69 42 L84 47 M30 90 L37 94 M37 88 L43 91",
                 0x44363A,1.2,172*scars)
        with place(c, chin*1.24, 78-6*pitch):
            c.scale(1-.54*turn,1)
            _mouth(c,mouth,smile,shade)
        for side in (-1,1):
            factor = 1 - (.15*turn if side<0 else .56*turn)
            if factor > .05:
                with place(c,bridge,0,flip=side<0):
                    c.scale(factor,1)
                    _eye(c,blink,gaze*side*(1-.59*turn),look,fierce,brow,focus,side,shade)
        if turn:
            hair(c,(-94,-40,-63,-44,-56,16,-48,47),rim,40*turn,2)
            hair(c,(-97,-35,-129,-49,-153,-4,-140,51),rim,67*turn,2)
        # The hairline follows the skull. The long, loose tress crosses the ear.
        with place(c,part,-134):
            mark(c,"-2 -3 C-72 61 -119 53 -98 131 Q-153 52 -111 12 "
                 "Q-52 -63 3 -33 Q72 -55 122 22 L132 110 Q89 57 -2 -3",rim)
            if glow < .6:
                mark(c,"53 -33 Q107 -71 157 12 L143 48 L96 47Z",rim)
                lock(c,(-1,-7,-46,26,-109,25,-111,104),51,6,.68,ink=rim)
                lock(c,(-3,-1,-34,-62,-99,-15,-137,42),44,4,.87,ink=rim)
                lock(c,(2,-3,69,-41,91,110,168,39),69,1,.29,ink=rim)
                hair(c,(-51,-28,-91,-22,-111,13,-122,34),W,4,2,155)
            else:
                hair(c,(0,-13,-67,54,-121,3,-165,97),0xB2DAFF,43,2,158)
                hair(c,(9,-19,94,-33,97,59,64+9*sin(4*t),119),0xF69CDB,19,2,172)
                hair(c,(-13,-5,-67,44,-97,21,-164,88),0xA3E5F5,6,2,199)
            hair(c,(-92,63,-31,30,-2,16,0,0),sheen,7,1,160)
            hair(c,(0,0,-23,67,-170,98,-98+13*sin(3*t),244-64*wind),rim,4,2)
            hair(c,(-126,150,-146,204,-101,250,-87,246-41*wind),sheen,4,2,180)
            hair(c,(-125,152,-135,186,-120,229,-90,246-41*wind),W,1.6,2,116)
            hair(c,(-20,-4,-73,-47,-129,34,-110,84),sheen,14,2,148)
            hair(c,(-7,-14,-79,24,-117,-29,-120,58),sheen,9,2,170)
            hair(c,(-3,3,-13,39,-46,59,-57,71),rim,2.7,2)
            hair(c,(6,5,48,43,21+19*wind,88,4+14*wind,111),rim,4,2,245-160*glow)
            hair(c,(4,-2,106-35*turn,33,139-28*turn,134,55-17*turn,180),rim,8,2)
            hair(c,(35,9,86,41,122,95,98,129),W,4.3,2,145)
            hair(c,(0,-25,23,-68,63,-8,79,0),sheen,6,2)
