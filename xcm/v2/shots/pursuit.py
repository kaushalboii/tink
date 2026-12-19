"""The changing ink planes from the first swing of the mane to the impact."""

from math import cos, hypot, sin, pi
from random import Random

from xcm.engine.brush import box, ease, key, place
from xcm.engine.canvas import Path
from xcm.v2.characters import pounce
from xcm.v2.characters.fugitives import chase, valley
from xcm.v2.characters.nian import INK
from xcm.v2.characters.strokes import K, W, bloom, hair, mark, mix, shape, wash

SOOT = 0x050208


def _drag(c, knots, weight, ink, seed, alpha=255, load=.8):
    """Widen at the turn, then lift. Fibres stay on the same side of the stroke."""
    rng = Random(seed)
    a,b,d,e,f,g,h,k = knots
    guide = []
    for i in range(73):
        t = i/72
        u = 1-t
        x = a*u**3 + 3*d*t*u*u + 3*f*t*t*u + h*t**3
        y = b*u**3 + 3*e*t*u*u + 3*g*t*t*u + k*t**3
        dx = (d-a)*u*u + 2*(f-d)*u*t + (h-f)*t*t
        dy = (e-b)*u*u + 2*(g-e)*u*t + (k-g)*t*t
        jig = .052*sin(17*t+seed) + .028*cos(31*t+seed)
        width = weight*(.5*load + .55*sin(pi*t)+jig)*u**.45
        r = width/max(.1,hypot(dx,dy))
        guide.append((x,y,-dy*r,dx*r))

    def edge(at, rough):
        pts = []
        for j,(x,y,dx,dy) in enumerate(guide):
            offset = at + rng.uniform(-rough,rough) + .09*sin(.19*j+seed)
            pts.append((x+dx*offset,y+dy*offset))
        return pts

    for radius, opacity in ((1.22,.12),(.98,.29),(.75,1)):
        pts = edge(-radius,.055) + edge(radius,.077)[::-1]
        mark(c,Path().addPoly(pts,True),ink,a=alpha*opacity)
    for j in range(14):
        sign = (-1)**j
        strand = edge(sign*rng.uniform(.54,1.4),.095)
        end = rng.randint(38,73)
        mark(c,Path().addPoly(strand[rng.randrange(19):end],False),ink,
             rng.uniform(.6,3.6),alpha*rng.uniform(.29,.87))


def curtain(c,n):
    """Catch the temple on the second stroke. Leave the eye in the light."""
    if n==2346:
        _drag(c,(-107,464,127,367,211,297,432,181),75,SOOT,8)
        _drag(c,(47,666,213,591,423,493,656,321),87,SOOT,21)
        return
    if n < 2349:
        with place(c,-47,0):
            for i,(x,y,u,v,w) in enumerate(((-101,320,615,-22,22),
                    (-81,410,771,-50,116),(-91,641,1104,-117,131),
                    (210,674,1059,-121,158),(533,678,1016,155,36))):
                _drag(c,(x,y,x+312,y-23,u-115,v+95,u,v),w,SOOT,121+i)
        return
    # After the cut the brush runs in the opposite direction. The outside
    # bundles lift first while one heavy stroke still covers the shoulder.
    retreat = key(n,(2350,0),(2351,1),(2353,.84),(2354,0))
    release = n>=2354
    if not release:
        _drag(c,(503,-170,387,-27,178,138,-261,428),93,SOOT,417)
        _drag(c,(557,-223,301,-10,257,216,-311,572),54,SOOT,418)
    for i,(x,y,end,w) in enumerate(((593,-179,-321,108),(822,-138,-205,109),
            (1001,-79,-242,208),(1065,-131,101,175),(1410,-92,506,206))):
        if release and i in (0,1):
            continue
        shift = 95*retreat*(1 if i%2 else -1) - (132 if release else 0)
        if i==4:
            shift -= 78*retreat
        target = end+shift+(166 if release else 0)
        width = w*(1+.19*retreat)*(.68 if release else 1)
        _drag(c,(x+shift,y,x-141,109,target+325,375,target,677),
              width,SOOT,232+i,111 if n==2355 else 255)


def ridge(c,x,y,size,seed):
    # A dry left edge and a wet foot let the cliff dissolve into the valley.
    rng=Random(seed)
    with place(c,x,y,size):
        shade=wash(-83,28,37,212,0x544D52,0x8C8587,0xE9E5E4)
        for i in range(12):
            w=rng.uniform(37,133)
            h=rng.uniform(-11,31)
            dx=rng.uniform(-34,13)
            mark(c,f"{dx-w} 197 Q{dx-w*.35} 107 {dx-25} {h+38} Q{dx-14} {h-21} "
                 f"{dx+11} {h} C{dx+62} 73 {w*.46} 124 {w+25} 214Z",shade,a=23)
        for i in range(10):
            v=rng.uniform(-60,24)
            hair(c,(v,51+3*i,v-19,58,v-22,125,v-72,202),shade,13,2,33)


def _mist(c,x,y,r,ink,alpha,seed):
    rng = Random(seed)
    bloom(c,x,y,r,ink,alpha)
    for i in range(12):
        u = x+r*rng.uniform(-.81,.81)
        v = y+r*rng.uniform(-.58,.58)
        bloom(c,u,v,r*rng.uniform(.24,.53),ink,alpha*.47)


def _peak(c,x,y,size,seed,alpha=90):
    """Broken upper ridge, ragged near wall and a foot lost in the mist."""
    rng = Random(seed)
    with place(c,x,y,size):
        c.scale(rng.uniform(.64,1.28),1)
        for j in range(6):
            with place(c,rng.uniform(-9,7),rng.uniform(-5,9),1,rng.uniform(-6,6)):
                ink = wash(0,0,17,241,0x39343A,0x797473,0xD3CCCA,0xEBE5E4)
                mark(c,"-172 253 Q-85 133 -67 127 L-57 119 Q-57 84 -35 73 "
                     "L-31 46 Q-22 31 -21 18 Q-4 -12 7 3 Q26 23 45 95 "
                     "L60 87 Q83 79 102 151 L194 243Z",ink,a=.21*alpha)
                hair(c,(-3,8,-37,71,-4,83,-36,171),ink,18,2,alpha*.26)
        _mist(c,-43,147,123,0xE6DFDD,72,seed)


def roar(c,n):
    box(c,0,0,1280,540,wash(0,0,0,473,0x897E79,0xE6DFD9,W,0xCEC8C9))
    bloom(c,591,210,533,W,196)
    for i,(x,y,s) in enumerate(((38,-58,2),(262,65,1.31),(312,120,1.21),(423,193,.69),
                                (563,145,.86),(890,167,.72),(1035,115,1),(1269,54,1.66))):
        _peak(c,x,y,s,301+i,135 if i in (0,1,6) else 74)
    for j in (0,1,2):
        _mist(c,123+42*j,61+89*j,103,0x453C42,109,81+j)
    _mist(c,791,393,341,W,178,17)
    pounce.rear(c,n)
    _mist(c,603,479,180,0xF9F5F3,188,15)
    if n==2355:
        curtain(c,n)
    # The rim of the ravine dips under the lifted forepaw.
    dip = 105*(1-ease((n-2362)/15))
    with place(c,0,dip):
        mark(c,"-44 254 C180 572 831 555 1326 252 L1330 629 L-47 641Z",0x352F36)
        for i in range(11):
            lift = 49*sin(3*i)
            _drag(c,(-67,223+i*24,237,557+7*i+lift,897,567+13*i-lift,1407,208+21*i),
                  47+26*sin(i*.91),SOOT if i%3 else 0x665E63,17+i,210,.2)
        for i in (-1,1):
            with place(c,640,0,flip=i<0):
                for k in range(9):
                    y = 250+23*k
                    _drag(c,(690,y,505,y-92*sin(k*5),487,467,217,528),
                          35+13*sin(k*.91),SOOT,22+k,187,.68)
    valley(c,n)
    # The two sheets of wind open at different rates and dry out at the tips.
    strength = (1-ease((n-2378)/10))*ease((n-2355)/3)
    if strength>0:
        for i in (-1,1):
            with place(c,640,0,flip=i<0):
                rise = 63*sin((n-2358)*.29+2*i)
                _drag(c,(734,29+rise,520,-77,498,97+rise,226,128+rise),
                      51,W,109+i,234*strength)
                _drag(c,(728,381,439,592+rise,511,276,231,323+rise),
                      31,W,119+i,222*strength)
                _drag(c,(780,458,635,617+rise,448,409,366,489+rise),
                      17,W,127+i,185*strength)
    if n>=2406:
        box(c,0,0,1280,540,INK,47*ease((n-2406)/4))


def _house(c,x,y,s,angle,light=0,flip=False):
    """Broken ridge tiles and a few uprights under an upturned eave."""
    with place(c,x,y,s,angle,flip):
        wall = mix(0x726B69,0xE6DEDB,light)
        roof = mix(K,0x888284,light)
        mark(c,"-113 45 L-56 0 L112 51 L115 159 L-108 153Z",
             wash(-42,33,33,154,0x625B60,wall,wall))
        mark(c,"-148 74 Q-77 39 -67 -11 Q-24 -1 85 -5 Q108 47 142 66 "
             "Q42 57 9 66 Q-44 44 -67 4 Q-88 47 -148 74Z",
             wash(-13,12,-34,65,roof,0x484045,roof))
        hair(c,(-92,-19,-46,-5,75,-7,108,-9),roof,8,2)
        hair(c,(-66,-31,-47,34,-16,56,56,74),roof,12,2)
        for i in range(13):
            u=-60+12*i
            hair(c,(u,1,u+12,23,u+26,53,u+54,74+5*cos(i)),roof,
                 21 if i%4 else 5,2,160)
        for u in (-106,-76,-38,-1,37,79,110):
            hair(c,(u,34,u,69,u+3,140,u,157),roof,4,1,194)
        mark(c,"-112 62 L-7 74 L-12 79 L-116 69M-79 89 L-48 92 L-49 156 "
             "L-82 154ZM18 93 L88 92 L90 99 L13 102ZM38 123 L89 117 L91 126 L39 130Z",
             roof,a=194)


def _ravine(c,n):
    opening = key(n,(2411,1),(2418,.84),(2421,.62),(2424,0))
    box(c,0,0,1280,540,wash(0,0,22,498,0x413C3F,0x918B89,0xA59C99,0xF7F0E9))
    for i,(x,y,s) in enumerate(((37,-96,1.92),(155,-107,1.54),(264,-26,1.5),
                                (443,89,1.34),(342,239,.85),(716,111,1.41),
                                (984,42,1.82),(1226,-53,1.23))):
        _peak(c,x+327*opening,y,s,211+i,219 if i<5 else 101)
    for x,y,r in ((146,-96,2.2),(215,-24,1.85),(370,264,.88)):
        with place(c,x+352*opening,y,r):
            side=wash(-55,0,-9,204,0x29262D,0x615C5F,0xC7C0BE)
            for j in range(6):
                with place(c,13*cos(j*2.1),21*sin(j*1.17),1,8*sin(j*2.5)):
                    mark(c,"-164 236 Q-86 164 -42 57 L-12 -4 Q6 36 13 39 L18 38 "
                         "Q30 66 51 91 L66 99 Q88 157 198 215 Q-41 201 -164 236",side,a=37)
            hair(c,(-1,-8,19,42,45,123,166,179),side,21,2,67)
    _mist(c,645,384,392,0xFAF7F4,78,208)
    _mist(c,846,323,316,0xFAF7F4,95,209)
    size = key(n,(2411,3.8),(2414,2.57),(2418,1.36),(2424,1.19),(2463,1.19),(2468,2.5))
    rise = key(n,(2411,150),(2417,381),(2420,381),(2424,268),(2464,268),(2468,441))
    if n<2469:
        _house(c,271,rise,size, 21-24*opening,.29)
    _mist(c,217,467,271,0xD5CFCC,166,88)
    mark(c,"-48 428 Q423 641 1367 385 L1382 588 L-55 578Z",
         wash(0,395,0,555,0xBBB2B1,0x837A7B,0x211D23))
    for j in range(5):
        _drag(c,(-67,397+j*19,466,636+13*j,926,473+j*17,1351,362+j*29),
              53,0x4E4749,714+j,129)
    for j in range(7):
        _mist(c,21+j*126,425+54*sin(.42*j),143,0xF7F2EC,86,90+j)
    pounce.pursuit(c,n)
    if 2415<=n<2470:
        _house(c,1317,337+84*opening,1.6,4,.1)
    chase(c,n)
    if 2438<=n<2466:
        _gusts(c,n)


def _gusts(c,n):
    # Sweep in front of the face, then peel away above the mother and child.
    lift = ease((n-2448)/3)
    drift = 442*ease((n-2453)/10)
    pinch = 47*ease((n-2439)/6)
    a = 202*ease((n-2438)/5)*(1-ease((n-2458)/5))
    with place(c,-drift,0):
        x,y = 93+256*lift,318-61*lift
        _drag(c,(-87,53+pinch+281*lift,26,89+pinch+376*lift,44+329*lift,192+168*lift,
                 x,y),31,W,312,a)
        clear = 1-.51*ease((n-2445)/2)*(1-ease((n-2449)/3))
        _drag(c,(x-3,y-2,95+132*lift,413-346*lift,
                 280+180*lift,401-189*lift,495,478),22,W,315,a*clear)
        _drag(c,(-63,357,81,469,86,498,421,593),37,W,321,a*.87)
    with place(c,175*lift-132*ease((n-2459)/5),0):
        _drag(c,(1252,-97,1147,78,1278,210,817,435),32,W,369,a)
        _drag(c,(1382,295,1161,504,1002,470,933,603),36,W,370,a)

def _sky(c,n):
    box(c,0,0,1280,540,wash(0,0,0,520,0x403B41,0xA29C9D,0xB6AFB0,0x736C71))
    for i in range(7):
        u = (i-3)*201
        _mist(c,642+u,219+69*cos(i*3.5),247,0xE3DEDC,49,520+i)
    if n<2501:
        return
    low = key(n,(2501,429),(2508,521),(2511,609),(2518,324))
    for d in (-1,1):
        with place(c,640,low,flip=d<0):
            for j in range(4):
                _peak(c,205+103*j,174-72*j+41*cos(j+d),.85+.19*j,191+j,204)
            for j in range(4):
                _house(c,231+121*j,132+18*sin(j+d),.41,4,.27)
            _mist(c,322,85,273,0xAAA1A3,74,883+d)
            _drag(c,(722,144,592,175,397,237,-137,233),67,K,78+d,207)
    _mist(c,644,367,230,0xE3DCDC,62,115)


def _street(c,n):
    """Bank over the roofs. Carry the road and the runners into the distance."""
    x,y,scale,roll = pounce._curve(n,(2472,561,987,1.21,14),
            (2477,355,450,1.16,23),(2481,119,327,2.89,27),
            (2484,1068,304,1.42,-9),(2489,987,296,.86,-13),
            (2494,762,264,.68,-6),(2497,654,267,.89,1),
            (2500,666,277,2.02,4),(2504,689,584,3.13,2))
    rng = Random(277)
    with place(c,x,y,scale,roll):
        mark(c,"-24 -6 L-1846 722 L1674 693 L23 -4Z",wash(0,0,9,361,0xA8A0A2,0x594F54,0x211D23))
        for j in range(135):
            d = rng.uniform(32,611)
            side = rng.uniform(-1.75,1.75)
            hair(c,(d*side,d,d*.82*side,d*.82,d*.81*side,d*.81,d*.61*side,d*.62),
                 K,1.2+d*.007,1,rng.randrange(65,205))
        for d in (-1,1):
            with place(c,flip=d<0):
                for j in range(8):
                    z=.14*1.44**j
                    v=448*z+rng.uniform(-15,18)
                    _house(c,v,9*z,z*.76,rng.uniform(-5,5),.51-.049*j,d<0)
                    if j in (3,6):
                        with place(c,v-65*z,16*z,z):
                            hair(c,(0,85,3,15,-61,-72,-17,-161),INK,9,1)
                            hair(c,(-13,-41,37,-72,2,-86,68,-121),INK,5,1)
                            for k in range(6):
                                _mist(c,52*cos(k*2),-111+41*sin(k),53,INK,170,90+k)
            _mist(c,29*d,4,95,0xB5AEAD,161,19+d)
        for j in range(4):
            d = (61+25*j)*(.54+2*ease((n-2496)/6))
            with place(c,d*sin(j*4.2),d,d*.0028,sin(j)*26):
                mark(c,"-17 19 Q-81 56 -44 151 Q5 182 49 145 Q53 55 14 22Z",W)
                mark(c,"-24 2 Q-22 -41 0 -36 Q29 -42 25 5 Q19 28 -8 22Z")
                for k in (-1,1):
                    hair(c,(0,120,31*k,149,16*k,165,33*k,182+k*26*sin(n*.67+j)),K,19,1)
                    hair(c,(18*k,37,72*k,43,28*k,91,94*k,49),W,21,2)


    if 2476<=n<2487:
        # The eaves pass close enough to fill the field before the street opens.
        x,y,s = pounce._curve(n,(2476,1378,352,1.31),(2478,920,158,1.89),
                              (2481,641,3,4.33),(2484,-42,-52,2.7),
                              (2486,-473,69,2.26))
        _house(c,x,y,s,roll,.09,True)
    box(c,0,0,1280,540,K,69)


def _flight(c,n):
    # A dipped point becomes a hook behind the low roof. The hook crosses
    # the lens and lifts from the street on the opposite side.
    if n<2482:
        x,y = pounce._curve(n,(2472,-67,-88),(2474,306,119),
                            (2478,409,155),(2481,1091,741))
        curl=ease((n-2474)/4)
        _drag(c,(x,y,x-355*curl,y-168*curl,292,392,1433,717),68,SOOT,62)
    elif n<2497:
        x,y = pounce._curve(n,(2482,117,771),(2486,458,472),
                            (2491,1109,231),(2496,1244,-187))
        _drag(c,(x,y,x+195,y+181,969,738,175,615),39,SOOT,67)
    elif n<2511:
        y = key(n,(2497,67),(2500,208),(2504,61),(2509,-71),(2510,-234))
        x = key(n,(2497,646),(2502,322),(2505,-218))
        _drag(c,(1544,y-314,909,y+26,x-517,y+415,x,y-67),76,SOOT,71)
        if n>=2502:
            _drag(c,(1417,y+158,939,y+54,928,y-72,767,y-281),42,K,52,179)


def _impact(c,n):
    if 2513<=n<2524:
        # The dark column makes contact first, then a corona of separate
        # drops, and finally the displaced dust bank passes in front.
        tip=key(n,(2513,-28),(2516,279),(2518,492),(2520,625))
        load=1-ease((n-2520)/3)
        for j in range(3):
            x=637+j*29
            _drag(c,(x-52,-122,x+79,29,x-77,tip*.67,x-19,tip),28+14*j,
                  SOOT,42+j,load*223)
        if n>=2518:
            rng=Random(919)
            u=ease((n-2517)/4)
            for j in range(18):
                with place(c,640,464,u,11*j-94):
                    end=-rng.uniform(173,421)
                    _drag(c,(0,112,0,-81,21,end+132,17,end),rng.uniform(6,24),
                          SOOT if j%3 else W,87+j,load*237)
                    for i in range(8):
                        bloom(c,rng.uniform(-17,37),end+rng.uniform(-19,77),
                              rng.uniform(2,10),K,load*212)
    if 2520<=n<2535:
        pounce.emerge(c,n)
    if 2518<=n<2545:
        u=ease((n-2517)/12)
        a=229*ease((n-2517)/5)*(1-ease((n-2527)/16))
        for side in (-1,1):
            for j in range(13):
                x=640+side*(23+j*47)*u
                y=491-u*(327+91*sin(j*1.5)-17*j)
                _mist(c,x,y,93+31*cos(j),0xEEE9E9,a*(.25+.75*ease(j/6)),72+j)


def road(c,n):
    if n<2472:
        _ravine(c,n)
    else:
        _sky(c,n)
        if n<2505:
            _street(c,n)
        if n<2511:
            _flight(c,n)
        if n>=2513:
            _impact(c,n)
