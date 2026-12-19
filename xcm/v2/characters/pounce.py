"""The weight-bearing contacts, independent head turns and airborne poses."""

from math import cos, radians, sin
from xcm.engine.brush import place, key, ease
from .nian import beast
from .lion import _curl
from .prowl import flank, wisp
from .strokes import K, W, bloom, hair, mark, shape, wash


def _curve(n,*knots):
    times,*columns=zip(*knots,strict=True)
    return tuple(key(n,*zip(times,column)) for column in columns)


def tumble(c,n):
    x,y,size,tilt=_curve(n,(1153,1220,218,2.91,-18),(1154,566,54,.75,-23),
                         (1170,509,69,.67,-18),(1189,435,107,.57,-34),
                         (1192,423,117,.56,-39),(1194,412,183,.44,-89),
                         (1197,412,197,.411,-102),(1199,455,324,.3,-147),
                         (1206,561,296,.13,-207),(1211,646,256,.083,-279),
                         (1217,689,113,.032,-328))
    # The skull takes the hit first. The haunch stays high until the arc
    # rolls through the shoulder, then overtakes it at the bottom of the fall.
    spin=key(n,(1153,7),(1170,3),(1188,-9),(1193,-21),(1197,-34),
             (1200,-75),(1206,-147),(1212,-237),(1217,-302))
    drive=ease((n-1161)/30)
    drop=ease((n-1190)/9)
    sx=153+21*drive
    sy=71-15*drop
    hip=(-303-47*drive,67-80*drive-72*drop)
    if n>1156:
        # A widening arc of ink slips from the haunch as the body tumbles.
        u=ease((n-1156)/22)
        bend=ease((n-1190)/5)
        fade=ease((n-1156)/4)*(1-ease((n-1201)/14))
        turn=ease((n-1194)/7)
        theta=radians(spin)
        root=x+size*((sx-hip[0])*cos(theta)-(sy+hip[1])*sin(theta))
        base=y+size*((sx-hip[0])*sin(theta)+(sy+hip[1])*cos(theta))
        for j in range(22):
            q=37*sin(j*4.5)
            h=5*j-53
            hair(c,(root+q,base+h,root+171-205*turn+q,base+141-509*bend+h,
                    952+q+129*bend,351-743*bend+h,1099+q+136*bend,258+499*u-167*bend),
                 K,109-4*j if j<10 else 4+j%4,2,(105 if not j else 43)*fade)
    reach=sin(4*n/30)
    heel=ease((n-1174)/19)
    fore=(76-51*drive-92*drop,39+12*reach+158*drop)
    far=(64-104*drive-87*drop,337+17*reach-81*drop)
    hind=(-104-139*drive,241-102*heel-154*drop)
    other=(-154-77*drive,361-137*heel-241*drop)
    with place(c,x,y,size,spin,True):
        with place(c,-sx,sy,1.12):
            flank(c,n/30,hip,(fore,far,hind,other),drop*.48,1,(sx/1.12,-sy/1.12))
        wisp(c,-352,-56,n*.07,1.1)
    beast(c,x,y,size,t=n/30,side=-1,tilt=tilt,full=False,openjaw=.44+.12*reach)


def _rear_pose(n):
    # Shoulder then hip. Keep the grounded foot targets in field space, since
    # the rib cage, the heel and the head turn on different exposures.
    return _curve(n,(2349,725,114,358,94,1.48),(2356,714,126,382,104,1.35),
                  (2364,628,158,476,130,.97),(2368,671,192,493,191,.91),
                  (2372,735,168,537,239,.76),(2378,722,230,590,337,.619),
                  (2385,730,212,582,326,.616),(2390,711,216,574,327,.61),
                  (2395,661,303,570,286,.56),(2398,666,347,564,301,.545),
                  (2402,707,361,564,349,.548),(2404,764,310,595,340,.569),
                  (2405,1267,40,901,221,.78),(2407,1468,-112,1131,73,.7),
                  (2410,1732,-230,1345,-38,.61))


def _contacts(n):
    lift=ease((n-2370)/10)*(1-ease((n-2390)/7))
    launch=ease(n-2404)
    reach=ease((n-2363)/9)
    retreat=ease((n-2405)/5)
    front=(492+188*reach+169*lift+825*launch+457*retreat,478-132*lift-518*launch)
    far=(884-51*reach+8*lift+652*launch+548*retreat,469-211*lift-482*launch)
    hind=(419+157*launch+568*retreat,461-105*launch-226*retreat)
    back=(541+71*reach+126*launch+382*retreat,470-27*launch-381*retreat)
    return front,far,hind,back


def _stance(n):
    sx,sy,hx,hy,s=_rear_pose(n)
    anchors=((sx-51*s,sy+16*s),(sx+63*s,sy+29*s),(hx,hy),(hx+86*s,hy+32*s))
    offsets=[((x-u)/s,(y-v)/s) for (x,y),(u,v) in zip(_contacts(n),anchors)]
    return sx,sy,s,((hx-sx)/s,(hy-sy)/s),offsets


def rear(c,n):
    """Sweep from right profile over the shoulders to the left, then crouch."""
    sx,sy,s,hip,offsets=_stance(n)
    launch=ease(n-2404)
    x,y,scale,angle,side,jaw=_curve(n,
        (2349,1160,174,1.46,12,.09,0),(2351,1110,219,1.49,13,.07,0),
        (2353,1110,219,1.49,13,.07,0),(2355,1053,181,1.34,17,.04,0),
        (2361,750,263,.92,25,.04,0),(2365,747,301,.87,17,0,0),
        (2366,850,114,1.14,-9,1,.88),(2368,851,111,1.15,-10,1,.98),
        (2369,898,-9,1.59,-8,.47,1),(2370,903,-14,1.58,-8,.43,1),
        (2371,892,-46,1.02,-10,.26,1),(2372,881,-50,.98,-11,.19,1),
        (2373,796,-42,.72,-5,-.09,1),(2375,771,-29,.69,-1,-.33,1),
        (2376,739,48,.58,5,-.57,1),(2378,731,52,.56,8,-.62,1),
        (2379,733,68,.56,12,-.75,1),(2384,730,69,.55,14,-.76,.99),
        (2389,724,74,.56,13,-.73,.97),(2391,721,74,.56,13,-.7,.93),
        (2392,661,184,.55,10,-.21,.04),
        (2395,667,274,.56,15,-.10,.05),(2398,737,312,.54,21,.16,.03),
        (2400,788,315,.5,21,.31,.0),(2403,826,345,.47,21,.63,0),
        (2404,828,354,.47,21,.67,0),(2405,1440,5,.66,-26,1,0),
        (2408,1750,-180,.65,-20,1,0))
    with place(c,sx,sy,s):
        flank(c,n/30,hip,offsets,launch,0,((x-sx)/s,(y-sy)/s))
    lift=key(n,(2351,.61),(2366,1),(2381,0),(2396,.94),(2404,.37))
    beast(c,x,y,scale,t=n/30,side=side,tilt=angle,full=False,openjaw=jaw,
          lift=lift,upward=2366<=n<2392)
    if n<2366:
        wisp(c,x+332,y-87,n/30,1.04)
    if n<2406:
        for i in (-1,1):
            hair(c,(640+i*110,492,640+i*206,420,638+i*373,498,644+i*525,451),W,65,2,117)


def _bound(n,x,y,scale,pitch):
    """Unproject the two wrist contacts as the spine pivots over the ledge."""
    crash=1-ease((n-2423)/6)
    compress=ease((n-2450)/5)*(1-ease((n-2457)/5))
    step=sin((n-2435)*.247)
    sx=211-126*crash
    sy=13-144*crash-24*step+47*compress
    a=radians(pitch)
    def plant(u,v,dx,dy,foot):
        reach=(x-u)/scale+sx
        height=(v-y)/scale-sy
        px=reach*cos(a)+height*sin(a)-dx
        py=height*cos(a)-reach*sin(a)-dy
        contact=crash
        return (px*contact+foot[0]*(1-contact),py*contact+foot[1]*(1-contact))
    near=plant(868,468,-51,16,(146+197*compress-74*step,292-109*compress))
    far=plant(988,494,63,29,(64+89*step,317))
    # The far hind paw folds against the spine on entry and emerges last.
    hind=((1-crash)*(-146+119*step)+156*crash,304-316*crash)
    other=((1-crash)*(-19-87*step)+128*crash,248-261*crash)
    return sx,sy,(-419+72*crash,-18-52*step),(near,far,hind,other)


def pursuit(c,n):
    """Pitch the shoulders down on entry and shift the chase to the haunches."""
    if n<2421:
        _dive(c,n)
        return
    if n>=2462:
        if n<2470:
            _extension(c,n)
        return
    x,y,scale,angle,side,jaw=_curve(n,
        (2421,1061,373,.41,-31,-.44,.12),
        (2423,1055,374,.41,-29,-.48,.08),(2426,908,489,.53,-41,-.76,0),
        (2431,904,504,.61,-28,-1,0),(2432,776,435,.7,-22,-1,.14),
        (2433,589,324,.795,-16,-1,.88),(2439,578,325,.856,-16,-1,1),
        (2445,541,316,.889,-16,-1,1),(2451,589,312,.91,-17,-1,.82),
        (2453,735,311,.792,-24,-1,.07),(2456,744,311,.797,-25,-1,.04),
        (2458,830,373,.854,-21,-1,.01),(2461,821,402,.876,-18,-1,.04))
    pitch=key(n,(2421,93),(2426,47),(2431,22),(2436,-6),(2447,3),(2454,23),(2461,28))
    sx,sy,hip,feet=_bound(n,x,y,scale,pitch)
    with place(c,x,y,scale,flip=True):
        with place(c,-sx,sy,1,pitch):
            a=radians(pitch)
            neck=(sx*cos(a)-sy*sin(a),-sy*cos(a)-sx*sin(a))
            flank(c,n/30,hip,feet,0,0,neck)
    if n<2427:
        drag=1-ease((n-2423)/4)
        hair(c,(x+46,383,1232,76,1154,-8,214,17),0x373D42,133,2,249*drag)
        hair(c,(x+63,355,1293,74,1055,-2,541,9),K,8,2,192*drag)
    dive=1-ease((n-2421)/9)
    beast(c,x,y,scale,t=n/30,side=side,tilt=angle,full=False,openjaw=jaw,lift=.68+.26*dive)
    if n>=2431:
        with place(c,x,y,scale,angle):
            _ruff(c,n)


def _ruff(c,n):
    """An S from the brow to the neck with a second turn below the ear."""
    phase = (n-2431)*.22
    for j,(x,y,s,a) in enumerate(((195,-87,1.08,6),(176,-156,1.28,-39),
            (121,-127,.77,-28),(142,34,.99,24),(69,91,.89,12),(31,154,.64,45))):
        with place(c,x,y,s,a+8*sin(phase+j)):
            sweep = 86+54*sin(phase-j)
            c.scale(1,.8+.21*sin(j*2+.7))
            dye = wash(-24,-71,13,70,0x201E24,0x2E2A32,0x4A4249)
            shape(c,"-93 4 C-79 -62 -17 -105 68 -79 Q136 -56 161 -123 "
                  f"C188 -113 136 -23 204 {-sweep} Q191 -11 123 -6 "
                  "C70 2 70 88 -11 74 Q-92 58 -93 4",dye,3.2)
            mark(c,"-61 39 C-113 -41 -10 -104 37 -30 C63 19 8 56 -21 18 "
                 "C-48 -19 9 -54 15 -9 Q7 -33 -11 -7 C-15 17 34 18 16 -24 "
                 "C-13 -70 -83 -31 -61 39")
            hair(c,(-89,-18,-28,-159,104,-6,169,-148),K,14,2,191)
            hair(c,(-39,63,74,93,8,-51,161,-48),0xAF9876,8,1,132)
            for k in range(7):
                h=k*3
                hair(c,(-37,65-h,61,99-h,64,-29,216+h,-sweep),K,3,1,107)

    # Scumble across the root of the near horn where it meets the poll.
    hair(c,(18,-105,4,-222,91,-183,124,-282),0x393338,77,2,206)
    hair(c,(-42,-81,-84,-163,47,-184,60,-249),K,11,2,181)
    hair(c,(-23,-86,-38,-155,1,-146,25,-233),0xB89876,5,2,178)


def _dive(c,n):
    """A foreshortened head stays in shadow until the forefeet meet the ledge."""
    ink = wash(526,-4,621,372,0x302A30,0x4F4549,0x323A3D)
    if n<2418:
        x,y = _curve(n,(2411,1022,-32),(2414,1024,5),(2416,854,101))
        with place(c,x,y):
            shape(c,"0 12 C61 -39 -135 -3 -238 -63 Q-399 -123 -468 -69 "
                  "C-327 -109 -277 -18 -440 -17 Q-610 -30 -1032 123 "
                  "C-608 -42 -327 87 -170 45 Q-97 15 -123 47 Q7 33 0 12",0x373236,4)
            hair(c,(-287,-19,-621,-27,-804,49,-1075,131),K,11,2,183)
        return
    # The twist stretches the back into a single stroke. Paint the far
    # wrist first, then let the near knuckles pass under the chin.
    with place(c,1108,286,.59,-17):
        _diving_paw(c,True)
    with place(c,1056,326,.58,36):
        _diving_paw(c,False)
    mark(c,"-98 119 C212 154 529 -186 737 -135 Q1194 -101 1111 138 "
         "C901 102 711 10 352 98 Q-33 176 -98 119",ink)
    shape(c,"935 -7 Q1193 21 1226 251 Q1247 357 1124 355 "
          "Q1104 407 1032 369 Q999 353 1008 319 Q966 316 962 254 "
          "Q935 188 912 139",ink,4)
    mark(c,"830 -44 Q924 -81 1013 31 L1027 150 Q925 99 830 70",ink)
    hair(c,(-119,115,287,188,532,-69,950,143),K,5,2,195)
    hair(c,(312,56,548,-9,572,-152,811,-72),K,9,2,188)
    hair(c,(817,90,1021,105,832,278,1049,320),K,12,2)
    hair(c,(1017,-7,1094,35,1049,136,1113,238),K,10,2)
    mark(c,"1073 376 Q1080 300 1105 364 Q1133 346 1149 349 "
         "Q1111 391 1073 376 M996 279 Q964 260 985 204 Q981 260 1009 226 "
         "Q1047 278 1003 270 Q1021 286 996 279 M1098 269 Q1084 244 1121 203 "
         "Q1146 282 1098 269")
    hair(c,(1114,344,1161,348,1130,228,1203,206),K,13,2)
    hair(c,(1158,334,1091,418,989,383,1009,348),0x656166,17,2,184)
    hair(c,(991,250,1001,278,1016,245,992,231),0x54494D,8,2,159)
    hair(c,(1114,221,1104,269,1132,251,1119,240),0x54494D,9,2,157)
    for x in (1002,1110):
        bloom(c,x,261,15,0xA7947D,167)


def _diving_paw(c,far):
    shade=0x302C31 if far else 0x373F42
    shape(c,"-73 -41 Q-109 179 -60 186 Q-87 287 -29 273 Q12 298 48 264 "
          "Q102 263 76 192 Q93 51 61 -48",shade,9)
    for i in range(3):
        x=-58+47*i
        hair(c,(x+21,189,x-21,213,x+18,254,x-17,286),K,13,2)


def _extension(c,n):
    """Hold the stretched silhouette, then pull a narrow ribbon off the flank."""
    with place(c,-754*ease((n-2464)/2),-303*ease((n-2464)/2)):
        shape(c,"-57 -65 Q379 -87 807 119 Q1054 243 1320 261 Q1204 276 1129 237 "
              "Q1194 304 1322 389 Q1007 361 759 228 Q813 327 870 378 "
              "L792 373 Q678 324 652 261 Q459 182 322 126 Q165 34 -57 -65",
              wash(713,61,630,327,0x27242A,0x484F52,0x363D3F),5)
        for i in range(4):
            h=32*sin(i*1.7)
            hair(c,(182,-52+h,681,31+h,531,124+h,953,225+h),K,11-2*i,2,158)
        hair(c,(516,88,603,261,754,211,803,383),K,16,2)
        hair(c,(729,198,837,258,949,232,1117,288),0xBDA374,7,1,171)
        hair(c,(708,196,1011,217,892,377,1944,567),K,12,2)
    for j in range(4):
        x=627+j*211-314*ease((n-2464)/5)
        with place(c,x,174+j*54,.92,21):
            hair(c,(-135,-25,-96,105,24,-89,133,13),0x98D9DA,21,2,172)
            hair(c,(-111,7,-49,52,16,-62,81,-29),0x98D9DA,11,1,195)


def emerge(c,n):
    """Lift the heavy curls through the dust before the brow catches the light."""
    u=ease((n-2520)/7)
    y=key(n,(2520,762),(2523,561),(2526,415),(2532,473),(2534,486))
    with place(c,641,y,.76+1.24*u):
        bloom(c,0,-60,215,0x211D25,255)
        for d in (-1,1):
            with place(c,flip=d<0):
                for i in range(5):
                    with place(c,91-17*i,-18-39*i,1+.12*sin(i),-9-28*i+11*sin(n*.24+i)):
                        _curl(c,n/30,2*d+i,.39)
                hair(c,(3,59,23,-135,88,-41,134,-212),K,52,2)
                hair(c,(0,51,42,-117,54,-91,189,-145),0xAB946E,6,2)
