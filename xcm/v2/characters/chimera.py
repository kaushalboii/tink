"""Sha's two jaws. Both heads turn around the nose. Distances are in field units."""
from math import sin
from xcm.engine.brush import place
from .strokes import W, bloom, hair, mark, mix, shape, wash

SOOT = 0x09080D
SLATE = 0x26252A


def dragon(c, x, y, s, *, jaw=1, angle=0, colour=0x6EAFBD, third=True):
    """Long snout, two offset brows and a crown of broken horns."""
    with place(c, x, y, s, angle):
        # The throat stays behind the articulated mandible.
        h = 13 + 28 * jaw
        throat = mix(colour, 0x726F77, .68)
        mark(c, f"5 6 Q84 -39 107 -29 Q87 -18 65 {h-14} L43 {h} "
             f"Q51 {h-31} 5 6", wash(41, 33, 68, -32, throat, throat, SLATE))
        with place(c, 83, -18, 1, -jaw*28):
            mark(c, "15 -8 Q-12 -8 -34 21 Q-62 46 -73 21 Q-69 51 -41 38 "
                 "Q-22 28 -13 11 L-13 18 Q1 2 21 -3", SOOT)
            for i in range(11):
                u = -66 + 5*i
                v = 32 + 5*sin(i*.56) - 1.8*i
                hair(c, (u, v+2, u, v-2, u-4, v-5, u-3, v-7-(i%3)*2), SOOT, 4.6)
            hair(c, (-60, 38, -29, 49, -25, 6, 26, -7), SOOT, 5, 2)
            hair(c, (-42, 31, -27, 20, -1, 2, 15, -4), SLATE, 3, 1)
        mark(c, "1 -5 Q16 -8 22 -31 L14 -27 Q21 -35 27 -49 L19 -51 "
             "Q49 -80 109 -78 Q129 -77 145 -62 Q118 -59 100 -33 L123 -42 "
             "Q111 -29 82 -26 C51 -22 3 37 1 -5", SOOT)
        mark(c, "0 -5 Q8 -1 15 -10 L23 -9 L20 -16 L33 -24 Q28 -14 50 -17 "
             "Q19 6 0 -5 M10 -2 L17 0 L13 -5 M33 -28 L63 -45 L43 -29", SLATE)
        for i in range(16):
            u = 7 + i*4.9
            v = 6 - (i/15)**1.22 * 34
            hair(c, (u, v-4, u-1, v+1, u+1, v+4, u+4, v+7+(i%4 == 0)*5), SOOT, 5.5, 1)
        # Receding lengths and interrupted ridges separate the crown in silhouette.
        for i, (u, v, tx, ty, w) in enumerate((
                (41,-44,-9,-44,11), (39,-42,-3,-67,16), (50,-58,6,-103,15),
                (51,-63,20,-123,16), (52,-65,58,-137,21), (60,-64,94,-128,16),
                (76,-64,129,-101,21), (72,-51,138,-83,15), (77,-42,151,-61,11))):
            hair(c, (u,v,u+.32*(tx-u),v-2,tx-3,ty+7,tx,ty), SOOT, w, 2)
            hair(c, (u,v,u+.32*(tx-u),v-5,tx-2,ty+7,tx,ty), SLATE, w*.51, 1)
            hair(c, (u,v+1,(u+tx)/2,v-9,tx,ty+3,tx-3,ty+9), throat, 1.3+i%2, 1, 98)
        for i in range(7):
            hair(c, (72, -41-i*3, 75+i*3, -72+i, 128-i*6, -44-i*8,
                     125-i*2, -58-i*6), SOOT if i%2 else SLATE, 6, 2)
        mark(c, "5 -3 L13 -6 L12 -2Z M24 -16 L19 -26 L24 -25 L31 -17 "
             "M36 -19 L41 -36 L49 -28 Q56 -41 91 -51 Q75 -25 36 -19", SOOT)
        bloom(c, 65, -45, 25, colour, 74)
        mark(c, "48 -34 Q53 -45 65 -49 L80 -51 Q76 -48 71 -42 L64 -39 L56 -39Z "
             "M18 -31 Q18 -39 24 -44 L26 -29 L24 -25Z", colour)
        if third:
            mark(c, "32 -51 L40 -62 L43 -51 L35 -42Z", colour)
            bloom(c, 38, -53, 18, colour, 87)


def lion(c, x, y, s, *, jaw=1, angle=0, shadow=0):
    """Temple guardian. A dry curl at each cheek carries the broken edge."""
    def dye(rgb):
        return mix(rgb, SOOT, shadow)

    coal = dye(0x211E23)
    rim = mix(coal, 0x6F676F, shadow)
    ash = dye(0x9A9595)
    rose = dye(0xC58F84)
    ivory = dye(W)
    with place(c, x, y, s, angle):
        # Plumage flows clockwise down the far ear and back beneath the chin.
        shape(c, "-13 -34 Q-40 -43 -11 -72 Q28 -124 77 -108 "
              "C120 -147 148 -89 182 -116 Q182 -93 152 -98 "
              "Q220 -66 192 -30 Q211 5 245 -13 Q230 29 179 18 "
              "C158 50 145 85 86 72 Q55 110 29 83 L47 12Z",
              wash(81,-92,126,86,rose,ivory,rose,coal), 2.6, coal)
        hair(c, (13,-73,48,-141,129,-124,168,-87), coal, 12, 2)
        hair(c, (79,-79,82,-136,137,-106,182,-111), rim, 5, 2)
        hair(c, (48,-91,60,-16,-52,-69,-41,-26), rim, 5, 1)
        # Spiral at ear. The dark tip points back into the curl.
        mark(c, "89 -68 C98 -108 198 -84 194 -25 C182 -71 129 -91 116 -60 "
             "C149 -76 197 -31 172 14 Q151 -29 130 -13 C89 8 74 -26 89 -68", coal)
        mark(c, "99 -37 C92 -73 172 -66 168 4 Q132 -38 133 -30 "
             "C139 -11 108 -7 103 -24 Q121 -15 122 -34 Q106 -26 99 -37",
             wash(115,-56,140,-21,rose,ivory,rose))
        hair(c, (93,-20,114,-10,145,-31,105,-34), rim, 4, 2)
        hair(c, (175,-23,183,14,215,10,238,-7), rose, 13, 1)
        hair(c, (143,-76,188,-66,171,-19,212,-24), ivory, 9, 2)
        hair(c, (188,8,155,-32,106,21,90,80), coal, 32, 2)
        hair(c, (107,43,119,14,155,-9,194,36), rim, 9, 2)
        hair(c, (95,61,158,45,123,12,238,54), ivory, 13, 2)
        hair(c, (102,54,153,-39,189,60,243,18), coal, 16, 2)
        hair(c, (113,56,149,-7,201,56,232,40), rim, 6, 2)
        hair(c, (94,43,77,60,98,103,142,75), rose, 19, 1)
        hair(c, (60,48,64,80,63,98,15,95), rim, 10, 2)
        hair(c, (66,58,71,73,104,96,121,80), ivory, 7, 1)
        for j in range(5):
            hair(c,(96,57+j,87,18-j*4,147,2-j*4,186,18+j*2),rim,2,2,189)
            hair(c,(105,-21-j*2,110,-68,173,-49+j,167,12+j*2),coal,2,1,174)
            hair(c,(54,81+j,74,93+j*4,112,69,122,57+j*2),rim,2,2,173)
        # The near canine overlaps the lower jaw even at maximum gape.
        h = 43 + jaw*41
        shape(c, f"4 7 Q63 -13 97 2 Q101 20 69 {h-23} Q49 {h+8} 20 {h-4} "
              f"Q16 {h-23} 4 7", wash(25,57,61,11,dye(0xE7C8B9),dye(0x99675D)), 4, rim)
        with place(c, 19, h):
            shape(c, "-3 -19 L3 -12 L4 -18 L10 -11 L12 -19 L19 -11 L20 -20 "
                  "Q28 -12 37 -13 Q29 11 7 1 Q-10 0 -3 -19Z", ivory, 2, rim)
            hair(c, (-4,-7,-12,1,13,7,31,3), rim, 4, 2)
        # The back teeth share the moving gum line with the open mouth.
        with place(c, 91, 15, .91, (1-jaw)*27):
            shape(c, "7 -4 Q-12 44 -46 61 L-49 48 L-39 51 L-41 37 "
                  "L-30 39 L-32 25 L-23 30 L-21 13 L-11 20 L-11 4Z", ivory, 2, rim)
        mark(c, "-2 -26 C-27 -33 -37 -25 -38 -11 Q-22 -22 -15 -1 "
             "Q-11 9 -32 5 Q-21 17 -8 8 Q39 29 71 8 Q92 25 113 5 "
             "Q111 -20 94 -38 Q87 -85 50 -93 Q-1 -71 -2 -26", coal)
        shape(c, "3 5 Q35 17 84 -4 L74 14 L70 12 L68 20 L61 17 L55 29 "
              "L48 21 L46 39 L33 19 L29 26 L23 18 L22 22 L17 16 L16 23 "
              "Q9 12 11 30 Q1 22 3 5Z M79 -2 Q66 22 104 13 Q87 8 97 -9Z", ivory, 2, rim)
        # Flame-shaped brow plates and asymmetric nostrils.
        shape(c, "-14 -41 Q-28 -61 -6 -81 Q-9 -57 6 -57 "
              "Q3 -91 47 -112 Q19 -67 39 -64 Q43 -82 58 -83 L54 -66 "
              "Q86 -85 84 -100 Q109 -84 83 -59 L91 -63 "
              "Q80 -35 58 -38 Q44 -38 35 -27 Q-5 -19 -14 -41Z",
              wash(-4,-56,80,-49,ivory,ash,ash), 3, coal)
        mark(c, "15 -40 Q0 -65 14 -83 Q5 -67 35 -48 Q21 -50 15 -40 "
             "M10 -27 Q25 -24 30 -36 Q61 -59 76 -48 Q72 -35 89 -39 "
             "Q78 -24 68 -32 Q60 -28 43 -17Z", coal)
        hair(c, (57,-60,49,-33,31,-56,35,-29), rim, 4, 1)
        hair(c, (31,-36,33,-22,56,-41,38,-39), rim, 3, 1)
        hair(c, (20,-30,-5,-19,-27,-57,-46,-29), rim, 3, 1)
        mark(c, "43 -25 Q54 -34 68 -32 L56 -23Z M4 -32 L14 -29 L10 -24Z",
             mix(0xDB6551,0xD82B37,shadow))
        mark(c, "-2 0 Q-2 -26 23 -19 Q38 -25 54 -13 Q37 -18 30 -8 "
             "Q17 -16 8 -7 L8 2Z", ash)
        hair(c, (0,1,37,13,77,-18,97,-19), rim, 5, 2)
        hair(c, (2,-4,14,-22,41,-15,44,-9), rim, 3, 1)
