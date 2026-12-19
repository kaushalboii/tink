"""The ruined city is a single field. Depth comes from the cloud banks."""
from math import sin, cos
from xcm.engine.brush import place
from .strokes import W, K, mark, shape, hair, oval, wash, bloom
from .chimera import dragon


def _skull(c):
    shape(c, "-28 -8 Q-23 -37 4 -34 Q34 -32 31 -1 L22 12 L21 19 "
          "L9 21 L6 28 L-10 29 L-10 22 L-19 17 L-25 2Z",
          wash(-21, -19, 14, 12, K, 0x989394, W), 3)
    mark(c, "-20 -10 L-6 -6 L-13 6 L-22 0Z M4 -7 L21 -14 L14 2 L7 5Z "
         "M-5 7 L0 14 L-7 15Z M-24 0 L-39 3 L-23 8Z M21 3 L39 6 L22 11Z")
    hair(c, (-22,-20,1,-34,12,-38,26,-19), K, 6, 2)


def titan(c, n):
    """A stone ape carries two skulls through the dust."""
    clay = wash(151,265,264,322,0x232025,0x78706B,0xB7ABA1,0x4B4445)
    stone = wash(322,214,370,286,0xB8AFA5,0x443E3F)
    # Split stance and a chain of scutes curling off the flank.
    mark(c, "204 287 Q144 319 134 349 L89 376 L48 413 L99 411 "
         "L159 380 L210 343 L247 385 L238 421 L282 399 L306 379 "
         "L274 340 L244 297Z", clay)
    for x,y,a,b in [(212,281,91,399),(175,315,76,360),(225,311,284,379),(244,312,304,385)]:
        hair(c, (x,y,x+8,y+20,a,b-31,a,b), K, 24, 2, 188)
    for j in range(7):
        with place(c, 117+j*15, 299+18*sin(j*.51), 1.2 if j==0 else .6, j*36):
            mark(c, "-9 -8 L-2 -12 L9 -5 L7 5 L-6 8 L-11 3Z")
    mark(c, "162 183 Q209 167 244 222 Q284 213 297 271 L274 298 Q248 283 229 331 "
         "Q209 314 172 317 Q195 237 162 183", clay)
    hair(c, (188,181,178,253,223,281,176,326), K, 31, 2)
    hair(c, (191,291,191,274,261,299,254,278), K, 12, 2)
    mark(c, "185 233 L163 208 L157 187 Q164 150 205 140 L220 166 "
         "L208 185 L237 207 L209 235Z", stone)
    hair(c, (210,150,192,136,119,195,202,206), K, 17, 2)
    hair(c, (211,161,148,195,152,218,225,244), K, 19, 2)
    mark(c, "275 248 Q312 247 311 281 L344 255 L361 230 L387 256 L361 306 "
         "L331 313 L293 299 L271 291Z", stone)
    hair(c, (277,283,278,300,362,333,379,270), K, 13, 2)
    hair(c, (337,243,366,245,373,276,382,284), K, 9, 2)
    # Overlapping shoulder plates, wrist facets and highlights anchor the fists.
    mark(c, "193 206 L178 185 L187 162 L204 158 L220 182 L206 188 M287 273 "
         "L297 239 Q320 244 338 263 L337 291 L306 282Z",stone)
    hair(c, (217,198,194,189,186,155,205,142), K, 11, 2)
    hair(c, (313,281,311,249,326,230,341,220), K, 8, 2)
    hair(c, (228,240,234,272,203,281,187,293), K, 8, 2)
    hair(c, (209,272,226,296,274,283,256,243), K, 6, 2)
    hair(c, (165,322,148,334,91,391,83,413), 0x82796D, 14, 2)
    for i in range(8):
        with place(c, 220+i*12, 190+9*i+6*sin(i*3), 1-i*.032, 23+i*14):
            mark(c, "-3 -6 L6 -9 L9 3 L5 11 L-7 1Z")
    for x,y,angle in ((217,165,-20),(362,240,-9)):
        with place(c,x,y,1,angle):
            shape(c, "-18 -11 L-9 -22 L13 -19 L26 -7 L16 21 L3 27 L-12 9Z",0x211E21,3)
            for i in range(4):
                hair(c, (-15+i*3, -19+11*i, -8, -25+11*i, 26, -24+11*i,
                         22, -6+11*i), K, 17, 1)
    with place(c,361,229,1,-12):
        mark(c, "-4 -35 L3 -36 L1 57 L-2 45Z")
        for i in range(2):
            with place(c, 0, -34-43*i, .78+i*.28, i*-12):
                _skull(c)
    with place(c,262,232,1,-18+2*sin(n*.14)):
        mark(c, "-22 -21 L-20 -35 L-11 -30 L-7 -37 L-3 -32 L2 -45 "
             "L16 -34 Q34 -15 25 8 Q28 32 -4 31 Q-35 26 -22 -21")
        mark(c, "-12 -27 Q5 -22 6 -11 L15 -20 L22 -3 Q14 -8 11 -4 L1 -10 "
             "L-18 -5 L-8 -14Z", 0xA79E94)
        oval(c, 4, -17, 3, 5, 0xFFC660)
        oval(c, 4, 10, 16, 15, 0xC7A05E)
        shape(c, "-13 13 Q-14 -7 10 -5 L17 -2 L12 8 L10 1 L0 -1 L-6 7 L-5 0Z "
              "M-11 9 Q-10 28 16 19 L17 11 L10 18 L7 15 L3 19 L1 14 L-4 17Z", W, 1.6)
        hair(c, (-15,-20,-31,1,-30,20,9,32), K, 8, 2)


def serpent(c, n):
    soot = 0x151319
    scales = wash(1028,213,1063,417,soot,0x595658,0xB6CECD,soot)
    tail = sin(n*.15)
    hair(c, (1145,298,1127,233,1120,212,1088,204+6*tail), soot, 9, 2)
    for i in range(6):
        hair(c, (1095,208,1072,181+10*i,1066,164+13*i,
                 1050+7*cos(i*2),177+10*i+10*tail), soot, 5, 2)
    mark(c, "997 403 Q1016 383 1043 344 Q1114 223 1184 280 "
         "Q1239 342 1146 376 Q1058 376 1014 430", scales)
    hair(c, (1028,377,1120,213,1193,250,1198,328), soot, 22, 2)
    hair(c, (1068,368,1107,250,1209,292,1172,356), soot, 16, 2)
    mark(c, "924 227 Q966 199 999 220 Q1047 246 1030 317 Q1025 381 1105 375 "
         "Q1065 437 956 428 Q948 395 977 338 Q1003 241 924 264Z", scales)
    hair(c, (936,218,1030,170,1026,287,1023,350), soot, 26, 2)
    hair(c, (929,250,1033,282,958,396,951,405), soot, 11, 2)
    for i in range(8):
        y = 287+i*13
        x = 997 - max(0, i-3)*3
        hair(c, (x-12,y,x+2,y+3,x+11,y+2,1019,y-5), soot, 2, 1, 166)
    dragon(c, 840, 272, .88, jaw=.71+.26*sin((n-1071)*.21))


def wing(c, n):
    """A frontal bird banks behind the guardian."""
    with place(c, 635, 274+7*sin(n*.24), 1, 3*cos(n*.22)):
        for d in (-1, 1):
            with place(c, 5*d, -2, 1, d*8*sin(n*.23), flip=d<0):
                for i in range(10):
                    span = 114 - i*7.8
                    end = -11+4.3*i+10*sin(n*.25-.1*i)
                    hair(c, (3,2,72-i*3,-45,68-i*3,end+6,span,end),
                         0x17161A, 14, 2, 198-7*i)
                    hair(c, (4,5,47,-29,54-i,end,span-6,end),
                         0xB1A7A0, 1.4, 1, 148)
                hair(c, (2,2,56,-43,57,-18,96,-18), K, 4, 2)
                hair(c, (3,11,1,23,33,20,38,33), K, 6, 2, 133)
        shape(c, "-7 6 Q-22 -10 -8 -17 L-11 -28 L-3 -20 L6 -23 L6 -18 "
              "Q15 -15 7 2 L13 21 L-1 13 L-8 20Z", 0x382F30, 1.7)
        mark(c, "-8 -11 L0 -9 L5 -14 L2 -6 L-2 -2Z", 0xAA9982)


def wyvern(c, n):
    """Distant animal climbing out of the dust to the right of the tower."""
    with place(c, 775, 363, .86, 2*sin(.15*n)):
        for x,y,a,f in [(56,-12,8,False),(0,1,-28,True)]:
            with place(c, x, y, 1, a+6*sin(n*.23), flip=f):
                shape(c, "0 0 Q-11 -53 -53 -66 Q7 -72 58 -39 L67 -46 "
                      "Q53 -28 71 -2 Q46 -8 45 9 Q31 -1 17 7Z", 0x605859, 2, 0x403B3C)
                for u,v in [(69,-2),(45,9),(17,7)]:
                    hair(c, (52,-41,28,-59,u-12,v-12,u,v), K, 3, 2, 124)
        hair(c, (-16,-18,66,-28,59,20,7,56), 0x41393D, 29, 2)
        hair(c, (43,-2,74,15,5,35,-5,99), 0x41393D, 16, 1)
        mark(c, "-35 -1 L-23 -19 L-26 -39 L-14 -28 L1 -33 L4 -21 "
             "L21 -26 L12 -14 L18 -9 L-9 -11 L-23 0 L-16 -10Z", 0x302F34)
        oval(c, -17,-18,2,2,W)


def hydra(c):
    """Five different silhouettes. The central hooked beak leads the arc."""
    ink = 0x292729
    for x,y,a,s,flip in ((425,136,-9,.81,True),(578,145,-6,.96,True),
                         (605,141,-19,1,False),(710,145,1,.84,False),(868,148,12,1,False)):
        with place(c,x,y,s,a,flip=flip):
            for j in range(7):
                u,v = 80+15*sin(j*3+x), -84+5*j
                hair(c,(u,v,126+j*6,-103+j*7,163+j*6,-39+j*8,
                        203+j*6,-119+6*j+36*sin(j+x)),ink,23-j*2,2)
                hair(c,(81,-34,129,23,69+j*8,78,10+j*9,110+14*sin(j)),ink,
                     17-j*2,2)
            hair(c, (134,-113,245,-20,110,153,26,135), ink, 71, 2)
            hair(c, (92,-106,186,-8,111,105,45,95), ink, 27, 2)
            hair(c, (61,-46,149,-111,182,-37,269,-118), ink, 34, 2)
            if x == 605:
                mark(c, "0 18 Q-2 -90 92 -125 Q180 -107 105 -13 "
                     "L85 21 L69 -13 L59 -1 L60 -34Z",ink)
            else:
                mark(c, "1 12 Q-6 -3 12 -19 L28 -51 L21 -84 L39 -70 Q80 -117 89 -86 "
                     "L151 -104 L118 -66 Q116 -34 96 -27 L89 -37 Q52 -9 23 -8Z",ink)
                hair(c, (119,-64,99,-28,35,68,7,17), ink, 29 if flip else 18, 2)
                hair(c, (73,-15,67,-4,17,49,4,8), ink, 11, 2)
                for j in range(9):
                    u = 11 + j*8
                    v = -8 - .34*j*j
                    hair(c, (u,v-7,u-3,v,u-2,v+5,u+2,v+9-j%3*3), ink, 7)
                    hair(c, (u,v+33,u-2,v+29,u-4,v+22,u-4,v+17-j%3*3), ink, 5)
            hair(c, (38,-40,39,-73,67,-64,68,-116), 0x983430, 13, 2)
            if x in (578,868):
                hair(c, (16,-36,14,-72,6,-53,25,-105), 0x983430, 9, 2)


def back_view(c, n):
    """Nian drops between us and the temple. The back occludes her face."""
    cloud = 0x95DFE2
    mark(c, "-54 245 Q-89 39 -34 35 Q-5 18 42 41 Q85 37 54 247",
         wash(-57,61,61,55,0x393739,0x989C97,0x403D40))
    for d in (-1,1):
        with place(c, d*41, 20, flip=d<0):
            u = 12*sin(n*.16+d)
            hair(c, (29,234,32,155,-21,65,12,44), K, 7, 2)
            hair(c, (22,173,-3,151,43,78,-4,61), 0xC0A471, 6, 2)
            hair(c, (32,177,16,198,-45,134,6,77), K, 9, 2)
            hair(c, (34,123,61+u,65,139,81,77+u,-8), cloud, 13, 2)
            hair(c, (77+u,-8,93,23,109,6,91,46), W, 6, 1)
            bloom(c, 90,41,40,cloud,78)
            hair(c, (33,52,102,58,87,141,173,73+u), K, 3,2)
            hair(c, (32,51,106,69,146,3,120,6+u), cloud, 8,2)
    oval(c, 0,33,59,23,K)
    for i in range(14):
        a = -3.62+i*.305
        toss = 13*sin(n*.26+i) + 23*sin(i*2.15)
        with place(c, 49*cos(a),41+23*sin(a),1.16-i%4*.103,77+a*57.3+toss):
            if i%3 == 1:
                shape(c, "-22 10 C-39 -31 14 -25 8 -63 "
                      "C42 -33 6 -7 13 6Z",0x463F43,3)
                hair(c, (-13,8,-29,-24,29,-22,7,-65),K,12,2)
                hair(c, (-19,8,-23,-30,21,-17,9,-59),0xC0A471,4,2)
            else:
                shape(c, "-22 10 Q-34 -19 -8 -31 Q20 -40 21 -56 "
                      "C32 -22 2 -22 13 6Z", 0x585257,3)
                hair(c, (-12,8,-51,-51,13,-18,18,-58),K,9,2)
                hair(c, (-21,-12,-15,-32,11,-24,20,-53),0xC0A471,3,1)
            hair(c, (-23,-7,-27,-43,32,-32,20+toss*.37,-76),K,5,2,192)
            mark(c, "-19 5 C-13 -20 14 -9 0 1 Q7 -12 -19 5 -12 16")
    for j,(x,y,a) in enumerate(((-36,29,18),(-9,14,-16),(22,22,30),(6,38,56))):
        with place(c,x,y,.91,a,flip=bool(j%2)):
            shape(c,"-26 7 C-41 -38 7 -46 36 -21 Q39 -7 53 -18 "
                  "C39 7 14 -9 10 13 Q-19 19 -26 7Z",0x453D45,4)
            hair(c,(-21,0,-23,-31,6,-28,38,-7),K,8,2)
            mark(c,"-15 8 C-35 -23 30 -24 2 4 Q-5 5 -7 -1 "
                 "C5 7 8 -16 -4 -8 Q-16 -4 -15 8")
            hair(c,(-12,-20,17,-43,36,5,54,-22),0xC0A471,3,1)
