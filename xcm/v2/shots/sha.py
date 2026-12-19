"""The violet currents, guardian and gathering of monsters."""
from math import sin, cos, pi
from random import Random
from xcm.engine.brush import key, place
from ..characters import bestiary
from ..characters.chimera import lion
from ..characters.strokes import mark, shape, hair, mix, wash as tint
from .reed import (K, W, at, blade, drag, ease, grad, line, loaded, mist, orb,
                   phase, sheet, spray, sweep, wash)


def _pagoda(c, x, y, s, color, angle=0):
    with place(c, x, y, s, angle):
        for i in range(4):
            r = 72-i*13
            h = -i*27
            line(c,[(-.6*r,h),(-.6*r,h-26),(.6*r,h-26),(.6*r,h)],5,color,210)
            for post in (-.24, .05, .29):
                line(c,[(post*r,h),(post*r,h-20)],4,color,176)
            line(c,[(-.55*r,h-14),(.55*r,h-14)],17,color,126)
            blade(c,-r,h-32,3,h-49,r,h-35,29,color,238)
            line(c,[(-r,h-39),(-r*.83,h-25),(r*.72,h-24),(r,h-39)],5,color)
            blade(c,-r,h-34,-8,h-47,-2,h-59,9,color)
            blade(c,r,h-34,2,h-46,-2,h-59,12,color)
            line(c,[(-.8*r,h+2),(.8*r,h+2)],4,color)
        line(c,[(0,-120),(0,-164)],3,color)
        spray(c,61,-39,-70,44,41,92,5,color)


def _fallen(c, x, y, s, angle, red):
    with place(c,x,y,s,angle):
        mist(c,32,9,278,32,K,179)
        shape(c, "-97 2 Q-97 -11 -64 -13 L4 -28 Q46 -72 94 -55 Q148 -59 184 -12 "
              "L223 3 Q129 5 95 -3 L85 12 Q68 24 36 6 L-48 3Z",
              tint(0,-56,0,7,0x82888A,0x3A3F43,0x1E2028), 2)
        for j in range(4):
            u = 50+j*20
            hair(c, (u,-47,u+17,-42,u+30,-27,u+34,-5), K, 4, 1)
        if red:
            mark(c, "14 -31 Q54 -76 112 -48 L171 -24 Q155 -15 122 -22 "
                 "L181 -4 Q212 25 318 13 Q267 38 192 24 L231 44 "
                 "Q110 16 99 -13 Q83 -53 14 -31",0x89131D)
            hair(c,(236,24,267,75,396,-11,467,35),0x8B1220,12,2,192)
        shape(c, "47 8 Q43 -15 66 -16 Q94 -28 128 -15 L143 -5 "
              "Q122 11 82 9 Q50 32 47 8Z",0x303539,2)
        for j in range(6):
            u = 57+j*12
            blade(c,u,-11,u+8,-5,u+7,10,3)
        shape(c, "-33 1 Q-29 -50 17 -45 Q51 -31 46 3 Q36 18 4 15 Q2 1 -33 1Z",
              tint(-31,-41,28,10,0x97A0A2,0x343F47,0x20202A), 2.7)
        hair(c, (-32,-11,14,-77,60,-36,46,0), K, 6, 2)
        hair(c, (-1,-31,24,-57,55,-16,54,1), 0x9D9695, 3, 2)
        blade(c,-173,-19,-14,7,56,32,8,0x7D7776)
        blade(c,-164,-17,-14,11,56,32,3)


def _plume(c, n, right):
    """Distinct paths. Ripples travel upward through a planted lower end."""
    t = (n-789)*.146
    rng = Random(445+right)
    col = 0x362A35 if right else 0x19121B
    for j in range(14):
        branch = rng.uniform(-1,1)
        knots = []
        # Continue over the ridge so the up-pan never exposes a flat cut.
        for k in range(180):
            p = k/125
            f = (21 if right else 16)*p - t*(.86 if right else 1) + branch*.8
            lift = min(1,p*7)
            if right:
                x = 680 + 768*p - 78*sin(pi*p) + lift*(24*sin(f)+18*cos(8*p))
                y = 390 - 509*p - 42*sin(p*6) + lift*26*sin(f+.27)
            else:
                x = 152 + 874*p - 54*sin(p*6.3) + lift*29*cos(f)
                y = 392 - 539*p - 89*sin(p*pi) + lift*30*cos(f-.3)
            ripple = 12*sin(36*p-t*1.23+j*.17+right*4)+7*cos(66*p-t+j*.51)
            # Vortices move away from the ground. Their outer edges break
            # free of the denser stream as they pass over the field.
            curl = 53*p - t*1.62 + branch*2.3
            loop = lift*(8+19*abs(branch))*(.55+.45*sin(23*p-t+right*3))
            x += loop*cos(curl)
            y += loop*sin(curl)+lift*branch*17*sin(f+p*13)
            offset = (branch*55 + ripple)*(.69+.31*cos(f*1.2))
            x += offset + 7*sin(f*1.38+j*.21)
            y += offset*.91 + 6*sin(49*p-t+j*.18)
            width = .7+(.22+.78*sin(11*p+branch*3-t*.61)**2)*(5 if j>7 else 13)
            knots.append((x,y,width))
        knots = [(sum(q[0] for q in knots[k:k+5])/5,
                  sum(q[1] for q in knots[k:k+5])/5,r)
                 for k,(_,_,r) in enumerate(knots[:-4])]
        loaded(c,knots,col if j!=8 else 0x804481,159 if j<8 else 117,12+j,9)
        if j%2 == 0:
            # Dry breaks are small, off-axis filaments that ride each contour.
            for k in range(6+j,103,13):
                a,b,d,e = [knots[k+i] for i in (0,5,10,17)]
                hair(c, (a[0]+9,a[1]-7,b[0]+21,b[1]-3,d[0]+4,d[1]+3,
                         e[0]-4,e[1]-8), col,3,2,192)
                spray(c,70+k+j,b[0],b[1],22,18,72,3,col,166)


def _aftermath(c, n):
    pan = 360*ease(n,854,863)
    grad(c,[0xF5F0EA,0xD7CDD2,0x877E80,0x241E26],540+pan)
    with place(c,0,pan):
        wash(c, 7, K, 97)
        rng = Random(188)
        for j in range(7):
            blade(c,17+j*16,209,129,54+j*17,245+j*23,147,31,0x706467,58)
        _pagoda(c,135,113,.33,0x877F80)
        for i in range(43):
            x,y = rng.uniform(-190,1460), rng.uniform(76,366)
            blade(c,x-211,y+30,x,y-54,x+161,y-6,48,0x5F585E,35)
            mist(c,x,y+18,223,63,W,83)
        with place(c,0,44*phase(n,789,854)):
            for i in range(39):
                x = rng.uniform(84,1390)
                y = rng.uniform(277,399)
                with place(c,x,y,rng.uniform(.32,.86),rng.uniform(-40,40)):
                    blade(c,-5,32,1,-43,2,-139,5,K,145)
                    line(c,[(-16,-110),(18,-106)],4,K,137)
                    blade(c,-192,17,-60,-18,65,9,13,K,97)
            for x,a in ((331,-18),(1196,23)):
                with place(c,x,354,1,a):
                    for h in (-26,0):
                        line(c,[(-51,h),(41,h-8)],24,0x52484A,171)
                        line(c,[(-51,h+8),(41,h+1)],2,K,161)
                    for u in (-32,27):
                        line(c,[(u,39),(u,-66)],4,K,113)
                        orb(c,u,12,22,22,K,154,3)
                    for j in range(6):
                        blade(c,j*6,-12,j*10,-58,j*12,-148+j*9,3,K,167)
            for x,y,s,a in ((954,409,.79,-5),(512,369,.67,3),(1140,420,.89,-6)):
                _fallen(c,x,y,s,a,False)
            mist(c,686,361,938,142,0xCDC2C2,62)
            spray(c,8,649,377,439,58,842,4)
            for j in range(48):
                x,y = rng.uniform(5,1188),rng.uniform(371,535)
                blade(c,x-166,y+6,x+21,y-9,x+141,y,6+j%15,W if j%3 else K,54)
            for j in range(6):
                hair(c,(370+j*89,427+j*16,520+j*12,438+j*8,519+j*93,385+j*28,
                        687+j*51,431+j*20),0x891622,7,2,153)
            _plume(c,n,False)
            _plume(c,n,True)
            hair(c, (456,369,493,277,703,258,803,142), W, 9, 2, 159)
            _fallen(c,635,443,1.08,2,True)
            spray(c,196,257,386,147,41,379,3)
            spray(c,103,903,412,203,39,579,3)
            mist(c,89,533,386,197,K,224)
            with place(c,-42,292,1,-16):
                shape(c,"-74 39 Q105 6 132 132 Q217 193 182 319 L-123 361Z",
                      tint(176,130,83,241,0x645E60,0x141117),5)
                for i in range(4):
                    for j in range(4-i):
                        orb(c,j*38,81+i*30,24,24,0x232025,235,5)
            for i in (0,1):
                with place(c,1061+184*i,486,1.09-i*.37,20):
                    mark(c,"-25 176 L-21 -229 L-8 -363 L7 -384 L21 -364 L27 165Z")
                    hair(c,(-14,-201,-15,-83,1,77,-26,139),0x443F46,13,2)
                    line(c,[(-66,-181),(54,-233)],26)
                    line(c,[(-53,-182),(34,-221)],6,0x61575F)
                    for j in range(7):
                        blade(c,-14,-226-j*17,2,-233-j*17,13,-250-j*17,7,0x6D6669,148)
                    spray(c,4,2,-104,22,91,156,4)
    wash(c,15,W,38,-210,-110+pan)
    sheet(c,0xB6ACA5,174*ease(n,857,861))


def _maelstrom(c, n):
    u = ease(n,872,914)
    pitch = ease(n,929,944)
    dark = ease(n,859,878)
    lift = ease(n,939,958)
    grad(c,[mix(0xABA099,0x3A3537,dark),
            mix(0xFFF7F2,mix(0x817976,0xD5CCC5,lift),dark)])
    wash(c,12,K,24)
    exit_y = 774*ease(n,944,951)
    root = 308-181*pitch-exit_y
    if n < 950:
        spin = ease(n,896,924)
        recede = ease(n,930,944)
        at(c, 698-66*recede, root, 1.13, -2-17*spin,
           1.09-.32*spin-.47*pitch)
        for i in range(6):
            for j in range(2):
                path = []
                # The inside curls over before the outer stream has completed
                # half a turn. The tail travels faster as the funnel tips over.
                for k in range(148):
                    p = k/147
                    r = (1-p)**1.34*949+(1-u)*(119+54*sin(i*7))
                    a = ((i//3)*pi + (i%3)*(.32+.63*u) + .17*sin(i*7)
                         + (n-897)*.055 + (1-u)*1.87
                         - p*(2.4+1.37*u) - (7.7+1.2*cos(4*i))*p**2.66*spin
                         - .16*sin(p*12+i+.15*j)*(1-.69*spin))
                    wave = (1-u)*37*sin(p*19+i+j*.23-n*.16)
                    q = r+wave+(1-p**6)*(11*sin(p*36+i*2+n*.14)
                                         +j*16+6*sin(j*9+p*51+n*.12))
                    load = sin(p*12+i+j*.55-n*.08)**2
                    w = (15 if j else 36+5*i+24*recede)*sin(p*pi)**.54
                    w *= max(.01, (.19+load if not j else 1.53*load-.61))
                    # The stream changes from a broad disc to a throat. Pull
                    # the inner turns down while the rim keeps its own tilt.
                    path.append((q*cos(a)+spin*15*sin(i+24*p),
                                 q*sin(a)+spin*(59*p*p+18*sin(i+18*p)),w))
                drag(c,path,0x77369D if j else 0x030106,144 if j else 255,4+2*i+j)
                if not j:
                    for k in (37,66,90):
                        spray(c,21+i+k,*path[k][:2],62,51,113,4,K,184)
                    dry=[(x+17*sin(f*.18),y+13,r*.33) for f,(x,y,r) in enumerate(path)]
                    drag(c,dry,0x090610,197,27+i)
        if spin:
            for i in range(4):
                knots=[]
                for j in range(64):
                    p=j/63
                    a=i*1.58+4.93*p+.14*(n-920)
                    r=16+182*p*p+8*sin(9*p+i)
                    knots.append((r*cos(a),52+(.73+i*.04)*r*sin(a),
                                  (14+i*3)*sin(pi*p)**.81))
                drag(c,knots,0x813BA2 if i==1 else K,189*spin,49+i)
        c.restore()
    if n<866:
        sheet(c,0xB6ACA5,148*(1-ease(n,861,866)))
    if n>938:
        size = .25+1.1*ease(n,944,954)
        drop = key(n,(938,251),(944,416),(947,285),(952,297),(956,131),(959,844))
        # Follow the receding funnel, then keep the strand above the field.
        root = max(-45, root)
        neck = max(355, (drop-root)/size)
        spread = 22+149*ease(150-root,0,170)
        with place(c, 693+59*ease(n,944,952), drop, size):
            for d in (-1,1):
                with place(c, flip=d<0):
                    mark(c,f"-22 {-neck} L{spread} {-neck} Q65 -312 112 -169 L141 -123 "
                         "Q108 -126 108 -69 Q132 6 48 0 Q80 -13 61 -64 "
                         "Q34 -110 0 -103Z",0x070509)
                    if neck>692:
                        hair(c,(0,-neck,314,-neck*.68,-229,-598,38,-437),
                             0x793097,39,2,146*ease(neck,692,1110))
                    for j in range(5):
                        hair(c, (77,-17*j-21,76,-2-j*16,48,-4-j*13,43-j*8,-24*j),K,17,2)
                        hair(c, (66,-51-j*22,124,-87,80,-193,188-j*53,-318),K,27,2)
                    hair(c,(19,-116,66,-203,-70,-310,-22,-479),0x723187,26,2,161)
                    sweep(c,(245,-527,86,-401,437,-297,175,-49),17,W,137,78+d)
                    sweep(c,(112,-55,156,-155,29,-209,134,-315),26,K,237,54+d)
                    sweep(c,(77,-195,131,-139,53,-39,77,-13),21,K,237,38+d)
        spray(c,95,721,85,185,124,307,4,W)


def _guardian(c, n, x, y, scale):
    shadow = 1-ease(n,975,978)
    roar = key(n,(974,.13),(980,.49),(989,.51),(997,1),(1015,1),
               (1033,.3),(1049,.42),(1087,.83),(1116,.96))
    with place(c,x,y,scale):
        # The lit flank faces the viewer. Two extended forepaws sink into the dust.
        col = mix(0x564D50, K, shadow)
        fur = tint(114,28,126,199,mix(W,K,shadow),col,col,mix(0xA7A19E,K,shadow))
        shape(c, "36 134 Q9 99 94 41 Q139 14 192 43 Q246 42 233 115 "
              "Q239 136 254 106 Q271 103 283 178 L235 179 L249 148 "
              "Q204 166 190 102 Q171 144 151 148 L99 193 L45 176 L102 124 L26 177Z",
              fur, 2.2, col)
        hair(c, (201,63,324,89,292,-68,231,-42), col, 6, 2)
        hair(c, (238,-44,172,-28,238,-99,164,-91), 0xAB7569, 10, 2, 170*(1-shadow))
        for i in range(4):
            hair(c, (150,91,80,108,21,104+i*9,1,145+i*9), col, 17, 2)
            blade(c, 281-10*i,157,267-10*i,162,266-10*i,177,5,col)
        hair(c,(54,128,109,181,126,123,100,186),col,29,2)
        hair(c,(91,125,99,85,228,132,198,58),0xDD846E,11,2,211*(1-shadow))
        lion(c,0,0,1,jaw=roar,angle=-5*roar+3*sin(n*.12),shadow=shadow)
        if n>=976:
            rim = ease(n,975,980)
            with place(c,angle=-5*roar+3*sin(n*.12)):
                for j,(curve,w) in enumerate((
                        ((-18,-54,29,-136,83,-128,154,-111),4),
                        ((116,-88,161,-106,205,-47,192,-18),5),
                        ((102,48,146,-34,195,64,242,20),7),
                        ((132,-27,174,-13,120,-86,98,-45),4),
                        ((-17,-31,-43,-24,-37,4,-15,-4),4),
                        ((82,4,73,18,40,14,3,5),3),
                        ((199,8,251,7,235,51,282,16),3))):
                    sweep(c,curve,w,K,211*rim,420+j)
                spray(c,136,108,-42,57,42,396,2.4,K,145*rim)
            sweep(c,(196,68,306,104,307,-43,233,-41),6,K,176*rim,26)
            mist(c,189,96,132,69,W,79*rim)
            sweep(c,(40,179,114,106,156,135,216,67),21,0xB97C69,112*rim,41)
        spray(c,82,29,124,83,69,148,6,W,160)


def _impact(c,n):
    """The landing sends two wakes up and around a pocket of clear air."""
    open_left = ease(n,961,968)
    clear = 1-ease(n,967,974)
    if clear:
        mist(c,340,389,594,412,0xECE6E3,247*clear)
        mist(c,829,404,494,268,0xECE6E3,239*clear)
    for j,(curve,w,release) in enumerate((
            ((338,-67,199,248,367,490,694,615),107,970),
            ((532,-83,412,56,434,343,651,534),54,965),
            ((741,-81,953,79,1059,390,895,532),102,963),
            ((1207,-56,1283,156,1190,409,940,586),96,971),
            ((-53,-87,10,288,104,532,507,624),62,966),
            ((125,127,105,327,400,483,791,550),78,970),
            ((791,655,542,619,288,442,149,26),71,965),
            ((56,-59,-128,556,606,504,445,638),76,966),
            ((681,271,634,172,660,36,709,-130),17,963),
            ((1092,510,1097,382,1213,317,1344,275),31,975))):
        fade = 1-ease(n,release-2,release+1)
        if fade:
            with place(c, (91 if j in (2,3,9) else -184)*open_left,
                       -57*open_left,1,-5*open_left):
                sweep(c,curve,w,0x040207,255*fade,348+j)
    if n>=962:
        # Dilute streams return in front of the eaves.
        for side in (-1,1):
            with place(c,702,488,1,flip=side<0):
                sweep(c,(155,48,390,-62,237,-311,694,-456),21,0x746E74,
                      181*(1-ease(n,967,974)),86+side)
    spray(c,88,263,318,188,107,279,6,K,169*clear)
    spray(c,34,936,296,163,156,351,5,K,171*clear)


def _first_breath(c,n):
    """A small seed blooms on twos. Each horn curls out into bare paper."""
    if n < 962 or n >= 978:
        return
    ink = 0x060408
    if n<965:
        mist(c,745,269,96,89,ink,201)
        sweep(c,(711,161,669,227,866,211,727,401),66,ink,245,106)
        sweep(c,(493,60,821,121,625,337,626,302),16,0x595155,164,131)
        sweep(c,(856,129,801,208,994,218,876,322),24,0x756C72,119,148)
        return
    # The trailing edge follows through while the face holds below it.
    size = key(n,(965,.77),(966,.77),(967,.92),(968,.92),(969,1.06),(975,1.12))
    y = key(n,(966,231),(967,307),(971,307),(976,206))
    strength = 1-ease(n,973,978)
    with place(c,744-73*ease(n,966,971),y,size):
        mark(c,"-245 34 Q-156 67 -139 -60 Q-165 -173 -60 -133 "
             "C19 -53 54 -208 118 -130 Q122 -65 213 -117 "
             "Q278 -80 227 27 Q288 92 176 165 Q60 234 -122 128Z",
             ink,a=255*strength)
        for j,(cx,cy,r,angle,hand) in enumerate((
                (-236,-107,150,1.69,-1),(-83,-177,92,2.2,1),
                (36,-187,127,1.71,-1),(179,-142,81,1.29,1),
                (213,-20,111,2.19,-1),(243,132,108,3.31,1),
                (-87,68,135,.81,-1))):
            turn = .45*sin(j*2.3+.36*(n-966))
            knots=[]
            for i in range(64):
                u=i/63
                a=angle+hand*u*(3.92+turn)
                d=r*(1.12-.34*u+.15*sin(5*u+j))
                w=r*(.89-.16*cos(7*u))*sin(pi*u)**.56*(1-u)**.74
                knots.append((cx+d*cos(a),cy+d*sin(a),w))
            drag(c,knots,ink,255*strength,411+j)
        mist(c,9,27,304,192,ink,241*strength)


def _brow(c,n,x,y,z):
    """Dry reflections describe the crown before the shadow yields to colour."""
    grey = 0x80757D
    strength = ease(n,968,969)*(1-ease(n,975,980))
    with place(c,x,y,z):
        for j,(curve,w) in enumerate((
                ((39,-42,58,-99,105,-69,96,-126),10),
                ((85,-58,50,-90,83,-98,77,-127),7),
                ((13,-43,-14,-58,3,-81,-10,-84),9),
                ((58,-45,125,-53,98,-79,132,-97),7),
                ((64,-33,101,-64,125,-18,96,-1),7),
                ((34,-35,25,-57,60,-50,38,-30),5),
                ((-19,-24,-64,-9,7,31,7,5),6),
                ((-18,-49,-42,-111,-1,-95,19,-123),6))):
            sweep(c,curve,w,grey,174*strength,88+j)


def _split(c,n):
    """The lifted brush leaves dark shoulders, opening a gap over the muzzle."""
    rise = key(n,(973,689),(975,554),(977,410),(980,376),(983,-137),(985,-274))
    split = ease(n,974,979)
    for j,(x,dx,w,offset) in enumerate(((499,-177,85,96),(537,-28,62,-55),
                                       (681,182,57,-59),(796,327,112,27),(838,474,47,76))):
        tip = x+(1 if dx>0 else -1)*54*split
        h = rise+offset
        for b in range(3):
            knots = []
            for k in range(46):
                u = k/45
                swing = sin(5*u+j)
                knots.append((tip+dx*u+w*(b-1)*.42+33*swing,
                              h+54*cos(4*j+b)-714*u, w*(.3+.37*b)*sin(pi*u)**.72))
            drag(c,knots,0x040208,239 if b==1 else 187,13*j+b)
        spray(c,31+j,tip,h-118,49,114,178,6,K,205)


def _eruption(c,n):
    grad(c,[0x403A3B,0xB1A7A0,0xDBD2CE,0xCFC6C4])
    wash(c,19,0x514A4E,51)
    pan = 405*ease(n,992,1017)
    _pagoda(c,112+pan,665,2.23,0x62595C,21)
    _pagoda(c,1238+pan*.6,604,2.11,0x443D40,-6)
    if n<978:
        mist(c,491,518,795,424,W,194)
        mist(c,1114,421,524,256,W,157)
        _impact(c,n)
    _first_breath(c,n)
    if n>967:
        z = key(n,(968,1.62),(970,1.96),(981,1.93),(1001,1.79),(1015,1.46))
        y = key(n,(968,623),(969,479),(970,479),(971,459),(972,409),(975,303),(977,242),(989,205),
                (997,204),(1015,223))
        x = 531+pan+28*(1-ease(n,970,976))
        if 973<n<985:
            _split(c,n)
        _guardian(c,n,x,y,z)
        if n<980:
            _brow(c,n,x,y,z)
    if n<977:
        drift = ease(n,969,974)
        mist(c,260-169*drift,506,466,222,0xECE6E2,255)
        sweep(c,(-92,237,382,91,577,614,775,512),96,0xE9E3E0,
              211*(1-drift)*ease(n,964,968),31)
        mist(c,602,578,565,105,0xEFE9E6,245*(1-drift))
        sweep(c,(124,-82,76,362,312,560,521,602),31,K,238*ease(n,965,970),81)
    for j in range(6):
        x = 59+j*119+pan
        blade(c,x,602,x+49,494,x+82,441+39*sin(j*4),16,K,138)
        blade(c,x,503,x+76,539,x+99,555,12,K,144)
    rng=Random(528)
    for j in range(49):
        x = rng.uniform(-175,1240)+pan
        y = rng.uniform(290,598)+.21*(n-982)**2
        with place(c,x,y,rng.uniform(.2,1.1),j*43+n*1.3):
            mark(c,"-12 5 L-7 -9 L3 -6 L13 11Z",0x2C2629,a=130)
    mist(c,643,613,1039,191,0xF3EEEB,187)


def _camera(n):
    """Quadratic dolly out, aiming at the nose instead of the centre of frame."""
    q = 1-phase(n,1024,1128)
    return (442 + 617*q**4.6 - 23*sin(q*pi),
            322 + 94*q + 75*ease(n,1034,1049)*(1-ease(n,1052,1064)),
            1+2.32*q**2.53)


def _wreckage(c,n):
    # Two rows of timbers cross the lens before the distant skyline settles.
    for x,y,angle in ((101,461,26),(338,513,-12),(1108,479,19),(1197,503,-17)):
        with place(c,x,y,1,angle):
            for j in range(3):
                u=65*j-56
                loaded(c,[(u+i*5,34-i*6,4) for i in range(17)], K, 255, 53+j)
            loaded(c,[(i*12-62,4-i*1.7,5) for i in range(15)], K,255,15)
    for j in range(18):
        u = j*77-58
        blade(c,u-141,513,u+13,428+95*sin(j),u+165,567,48,0x3D3536,81)
        mist(c,u,493,165,87,0x817B7A,81)
    if n<1061:
        for start, end, x, angle in ((1022,1046,168,27),(1045,1061,1124,-14)):
            u = phase(n,start,end)
            if 0<u<1:
                with place(c, x, -96+351*u, 2.2-.8*u,angle):
                    for j in (-1,0,1):
                        loaded(c,[(j*71+i*2,61-i*7,4) for i in range(19)], K, 246, 44+j)
                    loaded(c,[(i*11-118,11-2*i,4) for i in range(25)], K,255,5)
                    spray(c,92,0,11,72,34,134,1.6)


def _bestiary(c,n):
    x,y,z = _camera(n)
    grad(c,[0x211E21,0x615958,0xB3A9A2,0xE7E1DF,0xA09A9A])
    with place(c,x-442*z,y-322*z,z):
        bestiary.hydra(c)
        mist(c,656,285,599,279,0xE9DED7,106)
        mist(c,615,44,744,99,0x19171A,163)
        if n<1064:
            sheet(c,0x554E4C,244*(1-ease(n,1042,1066)))
        bestiary.wyvern(c,n)
        bestiary.wing(c,n)
        mist(c,797,381,513,164,0xDDDBDA,139)
        with place(c,66*(1-ease(n,1034,1053)),-188*(1-ease(n,1029,1051))):
            bestiary.titan(c,n)
        bestiary.serpent(c,n)
        wash(c,8,0x272327,65,-245,-237)
        mist(c,462,491,746,184,W,145)
        _guardian(c,n,442,322,.454)
        # Smoke washes over the rear figures at different heights. Keep the
        # skyline dark and break the flat division between body and rubble.
        mist(c,253,351,234,158,0xD3CACA,95)
        mist(c,454,392,127,98,0xE1D9D6,179)
        mist(c,831,362,142,97,0xD1CBCB,95)
        for j,(u,v,r) in enumerate(((223,322,91),(441,397,74),(758,244,51),
                                    (929,401,118),(994,379,84))):
            spray(c,121+j,u,v,r,r*.53,213,4,K if j%2 else W,89)
        for j in range(16):
            u = (j*307+15)%1280
            v = 462+28*sin(j*3.7)-.00021*(u-640)**2
            _pagoda(c,u,v,.42+.12*cos(j*33),0x474044,-28*sin(j))
            spray(c,101+j,u,v-11,67,24,85,4)
        for j in range(5):
            mist(c,50+j*221,432,204,83,W,128)
        for j,(u,v,s,a) in enumerate(((53,443,.83,12),(158,436,.5,-8),
                                    (556,443,.56,3),(839,479,.74,-13),
                                    (973,459,.64,-31),(1120,440,.78,-19))):
            _pagoda(c,u,v,s,0x171319,a)
            spray(c,55+j,u,v-60,52,36,127,6)
        for j in range(24):
            u = j*56
            v = 531-92*cos(.121*j)**2
            blade(c,u-112,v+34,u,v-48,u+121,v,32,0x473D41,72)
            blade(c,u-99,v+61,u+26,v-56,u+94,v+75,41,0x322E30,54)
            for post in (-24,-11,11,24):
                blade(c,u+post,v-4,u+post-7,v+9,u+post-16,v+46,7,K,99)
        mist(c,535,494,516,149,0xF8F3F0,204)
        _wreckage(c,n)
        wash(c,13,0x443D45,43,-43,298,1330,280)
        wash(c,181,0xF8F2F0,63,-188,262,1719,363)
        for j,(u,v,a) in enumerate(((11,483,8),(243,461,-3),(873,471,-9),(1137,406,-27))):
            with place(c,u,v,.88,a):
                sweep(c,(-117,64,-9,23,44,-12,201,3),18,K,152,63+j)
                spray(c,111+j,23,5,117,28,255,4,K,135)
        for u in (318,591,746,910):
            mist(c,u,466,153,57,W,128)
    if n<1046:
        sheet(c,0xE4DDDD,255*(1-ease(n,1019,1045)))
        if n<=1022:
            sheet(c,0x4B4447,116*ease(n,1017,1021))
        if n>=1023:
            with place(c,56,1229-333*ease(n,1022,1031)+876*ease(n,1031,1045),1):
                _pagoda(c,0,0,7,0x282327)
            if n<1033:
                # Debris fills the lens for three exposures before the next pullback.
                dy,scale = ((323,1) if n<1026 else (386,.55) if n<1028
                            else (497,.51) if n<1031 else (633,.44))
                with place(c,596,dy,scale,-23):
                    for j,(x,y) in enumerate(((-483,-49),(-290,-32),(-34,-504),
                                              (281,-27),(542,-60))):
                        loaded(c, [(x+i*(1.5*j-2),y+39*i,31+8*cos(i*.47)) for i in range(21)],
                               0x211B22,216,6+j,17)
                    loaded(c,[(171+i*22,91-3*i,36) for i in range(28)],K,178,23,19)
                    spray(c,53,287,95,196,89,377,12,K,102)
            mist(c,870,516,809,243,W,203*(1-ease(n,1031,1046)))
    if n>=1077:
        q = (1-phase(n,1077,1110))**6.73
        with place(c,641+1066*q,483-171*q,.85+2.8*q):
            for side in (-1,1):
                with place(c,84*side,-28,1,9*side,flip=side<0):
                    lag = 17*sin(.19*n+side)
                    sweep(c,(44,-41,8,-19,76,3,58+lag,56),12,0xA7E6E2,211,56+side)
                    hair(c,(41,-46,12,-18,68,7,52+lag,56),W,6,1,183)
                    mist(c,44,-21,41,65,0xB8EFE4,94)
            bestiary.back_view(c,n)
            spray(c,455,0,17,67,30,228,2.8,K,173)


def disaster(c,n):
    if n<861:
        _aftermath(c,n)
    elif n<959:
        _maelstrom(c,n)
    elif n<1016:
        _eruption(c,n)
    else:
        _bestiary(c,n)
    if n>=978:
        wash(c,17,0x998A83,28*ease(n,978,986),224,41,842,507)
    for d in (-1,1):
        mist(c,640+733*d,502,294,697,K,119 if n>966 else 45)
