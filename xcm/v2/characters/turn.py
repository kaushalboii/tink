"""The held exposures between the last breath and the reverse of the head."""

from math import sin

from xcm.engine.brush import place, key
from .gesture import _prayer
from .village_head import View, portrait
from .silk import lock
from .strokes import K, W, hair, mark, wash, shape

BLACK = 0x07060B


def _wave(c, start, middle, tip, width, light, phase):
    x,y = start
    a,b,r,h = middle
    lock(c,(x,y,x+51,y-43,a-r,b-h,a,b,a+r,b+h,*tip),width,phase,.78,light=light)


# From shoulder to crown, the locks open at two distinct pressures of wind.
# Hold the head until 2311. Change the outline of the hair on the beat at
# 2307, keeping the roots in place. Each guide has a bend and a return.
_FAN = (
    (54,62,130,212,236,116,303,148,357,174,403,215,361,297,55),
    (99,54,204,186,222,85,306,98,363,108,403,145,392,204,62),
    (63,-39,129,107,196,125,277,49,312,17,387,15,408,78,59),
    (59,-52,154,59,243,18,280,-7,312,-29,355,-39,383,-15,65),
    (64,-113,175,-33,208,-88,302,-100,392,-112,467,-3,370,54,94),
    (48,-117,141,-91,197,-24,266,-62,326,-95,380,-118,407,-37,36),
    (11,-158,105,-271,151,-116,241,-151,279,-166,311,-189,337,-167,63),
    (7,-192,79,-272,117,-183,154,-197,172,-204,184,-221,177,-247,41),
    (16,-148,110,-215,169,-113,228,-124,258,-130,291,-149,315,-138,42),
)
_FLARE = (
    (278,143,372,85,409,213,506,152),
    (335,121,424,105,492,178,413,197),
    (255,67,311,91,357,63,402,34),
    (270,-11,314,-64,384,-110,411,-46),
    (344,-78,443,-134,528,58,383,26),
    (299,-94,383,-152,442,-5,460,-118),
    (283,-181,355,-260,460,-205,430,-112),
    (178,-194,205,-200,226,-227,210,-253),
    (228,-125,285,-139,274,-192,340,-180),
)
_RIGHT = (
    ((304,174,382,195,389,231,369,309), (283,131,431,91,292,262,535,231)),
    ((279,132,369,103,385,213,369,256), (283,102,413,55,350,247,431,242)),
    ((268,51,337,58,382,65,357,156), (346,43,444,4,543,64,439,145)),
    ((263,-9,305,-42,375,14,379,41), (296,6,354,-45,386,-22,399,18)),
    ((334,-86,416,-109,478,-34,413,52), (356,-78,439,-124,492,-10,439,27)),
    ((262,-59,311,-72,369,-52,401,4), (298,-110,360,-138,425,-127,391,-202)),
    ((227,-154,253,-134,292,-188,332,-163), (189,-206,265,-286,381,-167,269,-174)),
    ((146,-199,183,-177,217,-191,211,-219), (172,-217,208,-198,218,-243,277,-223)),
    ((247,-109,296,-85,326,-160,387,-121), (263,-96,305,-79,345,-91,369,-140)),
)
_SWEEP = (
    (54,4,151,185,288,100,371,150,518,207,485,314,637,278),
    (55,-42,162,215,264,114,378,109,570,101,639,166,793,315),
    (29,-111,105,49,242,56,339,42,544,13,638,109,790,21),
    (28,-117,181,82,217,114,353,116,568,115,757,27,823,178),
    (44,-142,243,70,316,70,475,16,647,-42,704,-95,774,21),
    (78,-97,173,1,325,6,429,-4,559,-14,654,-72,718,-46),
    (11,-160,85,-237,234,5,409,-55,571,-110,628,-229,824,-108),
    (81,-174,111,-201,192,-176,194,-208,198,-238,153,-253,138,-243),
    (14,-154,106,-221,237,-85,333,-85,435,-85,553,-224,438,-165),
)
_FOLD = (
    (41,69,87,138,62,206,89,249,141,331,98,363,33,372),
    (31,74,105,137,27,204,82,260,130,310,94,351,54,343),
    (45,10,110,90,16,152,84,168,135,180,151,144,129,116),
    (38,-87,119,-20,41,68,84,123,124,172,157,145,178,125),
    (45,-112,126,-86,167,-68,154,-9,149,18,124,42,113,99),
    (54,-98,112,-20,147,-63,187,-44,211,-33,211,6,177,48),
    (26,-131,74,-168,117,-161,148,-129,181,-94,177,-75,152,-42),
    (14,-140,65,-135,147,-146,139,-198,131,-253,95,-245,96,-271),
    (32,-138,56,-142,111,-97,145,-94,167,-91,193,-57,173,-33),
)


def _stream(n, side, index, turn):
    """Lead with the root. Give the outside bend and the dry tip a later onset."""
    source = _FAN[index]
    target = _SWEEP[index] if side<0 else _FOLD[index]
    blown = n >= 2307
    hook = _RIGHT[index][blown] if side>0 else _FLARE[index] if blown else source[6:14]
    phase = n*.158+index*3.7+side
    wake = sin(phase)
    tip_lag = key(n,(2310,0),(2311,.27),(2314,.32),(2315,.75),(2318,.78),(2321,1))
    if side<0:
        tip_lag = key(n,(2310,0),(2311,.09),(2314,.15),(2315,.59),(2318,.74),(2319,.93),(2321,1))
    arc = []
    for i in range(7):
        r = i/6
        f = turn+(tip_lag-turn)*r*r
        if i<3:
            x,y = source[i*2:i*2+2]
        else:
            x,y = hook[2*i-6:2*i-4]
        u, v = target[i*2:i*2+2]
        if side<0 and i==6 and index<3:
            x -= (31,18,157)[index]
        arc.extend((x+(u-x)*f+r*8*wake,
                    y+(v-y)*f+r*9*sin(phase-r*1.7)+24*f*(1-f)*sin(index*2.6)))
    # The hand eases through the first bend. Keep a shared tangent as
    # control points switch to the second wind and then turn in depth.
    for d in (0,1):
        pull = (arc[8+d]-arc[4+d])*.42
        arc[4+d],arc[8+d] = arc[6+d]-pull,arc[6+d]+pull
    return arc


def _fan(c,n,turn):
    for side in (-1,1):
        with place(c,flip=side<0):
            fold = max(0,turn*side)
            drag = max(0,-turn*side)
            silk = wash(0,-107,58,218,BLACK,0x49444B,0x999397,0xC5BEBF)
            with place(c):
                c.scale(1+drag*.29-fold*.63,1)
                mark(c,"-6 -163 C134 -224 140 -87 192 5 Q217 65 193 301 L-8 352Z",silk)
                hair(c,(19,-2,152,24,155,177,322,124),silk,176,2)
                hair(c,(27,-68,160,22,241,-93,358,-68),silk,142,2)
                hair(c,(47,49,120,137,374,70,309,302),silk,156,2)
                hair(c,(64,-129,173,-209,217,-63,296,-86),silk,115,2)
            for i,guide in enumerate(_FAN):
                arc = _stream(n,side,i,turn)
                width = guide[-1]*(.86-.43*fold+.18*drag)
                light = (.83,.87,.9,.65,.76,.43,.49,.69,.36)[i]
                phase = i*8.15+side*.72+sin(n*.13)*.25
                if i==5 and side>0:
                    width *= .44
                lock(c,arc,width,phase,light*(.83-.26*drag),loose=.89,
                     bleed=(.72,.47,.38,.31,.24,.15,.05,0,.1)[i])
                if i in (1,2,4,6):
                    # Brush out again from the inside bend. Keep the fine tips
                    # with the hook even when the wind is almost edge-on.
                    a,b,u,v,m,k,x,y = arc[6:]
                    lift = sin(n*.22+i)*6
                    d = -1 if i==6 else 1
                    hair(c,(a,b,u+14,v-26*d,m+17,k-16,x+6,y+12*d+lift),K,8,2)
                    hair(c,(a,b+6,u-15,v+34*d,m-19,k+12,x-4,y+7*d+lift),K,4,1)
            if side<0 and n>=2307:
                lock(c,(68,50,115,110,200,175,299,162,
                        385,151,403+166*drag,308,504+138*drag,174),44,3,.77,bleed=.61)
            if drag:
                lock(c,(41,41,164,143,252,82,331,113,
                        425,145,462,175,346+272*drag,290),146*drag,3,.88,bleed=.71)
                # Join the separate tips into a deep shadow at the nape.
                # The overlying reflection leads into the back of the head.
                hair(c,(54,-72,236,197,377,-123,682,45),BLACK,182*drag,2,218)
                hair(c,(54,-101,286,133,419,-84,594,11),0x6D6870,66*drag,2,146)
                hair(c,(64,-129,236,69,448,-65,572,-135),BLACK,79*drag,2,214)


def _shoulders(c,turn):
    plate = wash(0,107,19,268,W,0xCFD2D6,0xA5A7A9)
    skin = wash(52,73,41,238,0xF0DDDC,W,0xF5E6E2)
    with place(c,-24*turn,-11,1,turn*11):
        shape(c,f"-46 159 Q-43 141 {-41+72*turn} 43 L{42+48*turn} 47 "
              "Q36 148 46 159 L172 195 L138 371 L-152 386 L-159 169 Q-65 178 -46 159Z",plate,2)
        for side in (1,-1):
            with place(c,flip=side<0):
                c.scale(1-turn*(.62 if side>0 else .17),1)
                mark(c,"0 184 Q0 155 41 132 L49 154 Q38 180 0 184",0x6D686E)
                shape(c,"129 219 Q184 138 224 191 C261 224 302 213 374 280 "
                      "C403 309 415 356 375 376 Q265 348 123 312Z",skin,3)
                hair(c,(253,210,319,233,380,259,392,312),K,5,2,189)
                shape(c,"51 154 Q123 185 201 117 Q215 136 193 176 "
                      "Q163 167 143 222 Q124 255 61 249",plate,2,0x665D63)
                hair(c,(201,117,139,145,171,234,69,249),K,11,2)
                hair(c,(199,118,231,121,185,218,193,176),K,5,1)
                hair(c,(58,163,61,196,31,237,16,248),K,2.6,1)
                mark(c,"136 157 Q104 177 119 193 Q131 201 87 233 Q119 204 114 197 "
                     "Q98 171 136 157",0x827E83)
                shape(c,"31 230 C51 304 163 192 261 261 L311 340 L29 341Z",
                      wash(121,249,119,310,0x302A32,BLACK),3)
                hair(c,(181,234,206,237,214,256,228,273),W,4,2)


def prayer_turn(c,n):
    """The clasp travels a shorter arc than the forehead, with a late wrist roll."""
    yaw = key(n,(2310,0),(2311,.43),(2314,.43),(2315,.7),(2318,.7),(2319,1))
    x = key(n,(2310,636),(2311,649),(2314,649),(2315,696),(2318,696),(2319,741))
    y = key(n,(2310,272),(2311,282),(2314,282),(2315,296),(2318,296),(2319,314))
    with place(c,x,y):
        with place(c,14*yaw,-6*yaw):
            c.scale(1-.024*yaw,1+.03*yaw)
            _fan(c,n,yaw)
        if yaw:
            # Fill the shadow underneath the chin before the neck comes in front.
            shadow=wash(0,0,8,176,BLACK,0x45414A,0x968F96)
            mark(c,"-84 10 Q0 -7 126 7 C119 87 161 138 200 143 "
                 "Q164 117 142 113 C164 142 104 154 64 166 "
                 "L-36 161 Q-134 154 -168 182 Q-64 123 -84 10",shadow,a=191)
            for i in range(6):
                hair(c,(91+6*i,11,95,92,143,122+i*6,181+i*4,119+i*8),shadow,7,2,167)
        _shoulders(c,yaw)
        if yaw>.5:
            # Pass over the shoulder but leave the near ear in front.
            for i in range(3):
                with place(c,flip=True):
                    _wave(c,(69,14+i*8),(210,100+i*26,47,-9),
                          (324,37+i*66,382,183+i*79),54,0x837980,n*.19+i)
        with place(c,16*yaw**2,-12*yaw**3,1,14*yaw+11*yaw**4):
            angle = key(n,(2310,0),(2311,22),(2314,25),(2315,38),(2318,43),(2319,78))
            portrait(c,n/30,View(angle,3),angle-13*yaw,blink=1,gaze=0,look=0,
                     smile=0,mouth=0,wound=False,surprise=0,prayer=True)
            for i in range(8):
                v=sin(i*2.5)
                hair(c,(57*yaw-7,-151+i,-3,-220+41*v,-133,-113+29*v,-149,-74+9*i),
                     0x88848C if i%2 else K,6+i*2,2,84)
            if yaw:
                hair(c,(57*yaw,-146,121,-163,181,-46,141,15),K,11,2)
                hair(c,(57*yaw,-144,96,-153,172,-33,125,27),0x7A7781,9,2,134)
                hair(c,(-48+45*yaw,-112,-14,-172,82,-107,51,-182),K,8,2)
        with place(c,78*yaw**1.8,259+39*yaw,1,15*yaw):
            for side in (-1,1):
                with place(c,flip=side<0):
                    c.scale(1+.5*side*yaw,1)
                    _prayer(c,0xFFF9F7)
                    mark(c,"0 8 L31 6 L55 93 L0 112Z",K)
