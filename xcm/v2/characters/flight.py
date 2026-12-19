"""The dive seen from above, and the reverse as the camera falls behind."""

from math import sin, cos, radians
from xcm.engine.brush import place, key
from .portrait import face
from .strokes import K, W, RED, mark, shape, wash, hair, oval, bloom

INK = 0x2D272F
SKIN = 0xFAEDE9
PRISM = (0xB6E1E2,0xFFE5B8,0xF7C4D4,0xECCDFB,0xBEFAE5)
CLOTH = 0x768589


def _streamers(c,t,twist):
    for i in range(17):
        h=sin(5*t+i*3)*93
        tip=209*cos(i*.893)+h
        color=PRISM[i%5]
        hair(c,(3,-68,-426,-368+h,-531,167+tip,-1106,tip-125*twist),
             color,141,2,132)
        hair(c,(-97,-57,-380,-232+h,-562,203+tip,-973,tip-225*twist),
             W,18,1,64)
        with place(c,9,-79,1,16*i-140):
            hair(c,(41,72,159,-283,433,52+h,320,119+h),color,151,2,149)
            hair(c,(76,72,153,-281,439,52+h,326,115+h),W,9,1,145)
        if i%3==0:
            hair(c,(46,-61,161,-341+h,534,9+tip,237,135+h),color,21,2,214)
            hair(c,(46,-67,164,-345+h,536,5+tip,242,133+h),W,4,2,205)
    bloom(c,0,-81,246,W,164)


def _train(c,t,twist):
    wave=sin(t*4.5)*89+48*twist
    end=31+wave
    cloth=wash(-564,-123,-365,301,0xD8D7D2,0xA2ACAC,CLOTH,0x4E555B)
    shape(c,"-159 195 C-318 252 -428 398 -774 211 "
          "C-589 329 -501 544 -144 425 Q-69 324 -159 195Z",
          wash(-133,174,-271,418,0x3C3940,0x585359,INK),4)
    shape(c,f"-168 158 C-267 3 -421 115 -557 {135+wave*.58} "
          f"C-695 {154+wave*.65} -722 {end-182} -975 {end-167} "
          f"C-799 {end-72} -813 {end+117} -707 {end+165} "
          "C-523 322 -357 135 -205 224Z",cloth,3,0x49474D)
    hair(c,(-167,149,-347,3,-405,219,-554,135+wave*.58),K,8,2)
    hair(c,(-949,end-155,-786,end-61,-877,end+241,-595,236+wave*.54),K,9,2)
    hair(c,(-788,end-68,-668,223+wave,-570,181+wave,-384,123),0x52525B,4,2,134)
    hair(c,(-240,283,-433,417,-627,272,-721,238),K,13,2)
    with place(c,-227,202,1,16*twist):
        shape(c,"-23 -105 Q-45 -11 -22 37 Q34 85 134 65 L169 20 Q24 18 1 -63Z",W,4)
        mark(c,"-19 -57 Q-26 -14 -12 29 L6 29 L-6 -9 L-8 14 L-15 -2Z "
             "M-1 50 L39 61 L35 50 L46 54 L52 46 L5 43Z")


def _trailing_arm(c,twist):
    with place(c,-154,-56-34*twist,1,8-5*twist):
        skin=wash(-116,-34,-107,49,0xE6D6D6,W,SKIN)
        shape(c,"26 -25 Q-83 -23 -217 -2 Q-246 12 -246 53 "
              "Q-88 37 -7 61Z",skin,3)
        hair(c,(-211,0,-171,-11,-44,-16,12,-38),INK,5,2)
        with place(c,-207,21,1,5-19*twist):
            shape(c,"27 -28 Q-43 -31 -123 -12 Q-142 -2 -126 31 "
                  "Q-59 18 -32 34 Q-19 -1 27 -28Z",wash(-109,-3,-2,61,INK,0x514D54,K),4)
            hair(c,(-11,-28,-31,2,-43,-6,-49,27),W,4,2,149)
            hair(c,(-122,-14,-127,2,-116,29,-102,32),W,3,2,139)
            # Wrist emerging from a foreshortened cuff. Keep the thumb in front.
            shape(c,"-119 -10 Q-133 -12 -139 -19 Q-147 -24 -153 -18 "
                  "Q-164 -23 -169 -14 C-181 -19 -188 -6 -184 10 "
                  "L-174 24 Q-166 36 -152 37 L-120 24 Q-128 8 -119 -10Z",
                  wash(-148,-22,-150,34,W,SKIN,0xD3BFC0),3.2)
            hair(c,(-122,-12,-131,2,-127,20,-117,25),K,4.3,2)
            hair(c,(-117,-10,-120,4,-118,12,-112,21),W,2.4,1,164)
            hair(c,(-153,-18,-155,-12,-150,-9,-148,-6),K,2.9,1)
            hair(c,(-169,-14,-168,-9,-164,-7,-165,-1),K,3.5,1)
            with place(c,-194,11,1,-8+10*twist):
                shape(c,"29 9 L-5 20 L-50 16 Q-156 9 -525 2 L-56 -14 "
                      "Q-45 -35 -17 -24 L33 -16Z",wash(0,-13,0,19,0x321F24,0x78444A,K),4)
                hair(c,(-61,-13,-165,-9,-311,-8,-501,0),W,4,2,161)
                shape(c,"-29 43 Q4 16 -29 6 L-29 -7 Q-1 -14 -29 -47 "
                      "Q6 -52 15 -18 L32 0 L14 23 Q5 52 -29 43Z",0xAAA19C,3)
                mark(c,"-3 -9 L8 0 L-5 10 L-15 0Z",RED)
            shape(c,"-139 24 Q-151 42 -168 33 L-176 24 C-180 16 -173 12 -167 15 "
                  "L-158 21 Q-154 13 -146 11",SKIN,2.7)
            hair(c,(-174,17,-170,15,-168,22,-164,23),0x735D61,1.5,1)
            hair(c,(-146,11,-141,7,-139,2,-138,-3),INK,2,1,132)


def _leading_arm(c,twist):
    with place(c,79,127,1,25*twist):
        shape(c,"-39 29 Q-31 -42 11 -36 Q92 -3 189 91 Q213 132 165 144 "
              "Q98 90 -39 29Z",wash(4,-48,33,128,0xE1CACC,SKIN,W),3.4)
        hair(c,(8,-34,92,-12,150,57,199,98),K,4,2)


def _forearm(c,twist):
    with place(c,79,127,1,25*twist):
        with place(c,156,110,1,5*twist):
            shape(c,"-47 -9 Q19 -35 43 17 Q-2 25 -41 61 L-172 133 "
                  "L-201 81 Q-117 34 -47 -9Z",wash(-48,-46,-67,91,0x675F67,INK,K),4)
            hair(c,(34,14,9,-15,-41,-1,-57,4),W,4,2,184)
            hair(c,(-168,137,-152,117,-191,72,-205,82),K,11,2)
            with place(c,-181,106,1,12-19*twist):
                # The fingertips overlap in profile. The thumb remains separate
                # below the palm as the trailing edge of the sleeve comes around.
                shape(c,"0 -23 Q-24 -37 -43 -35 Q-63 -37 -85 -55 "
                      "C-93 -61 -95 -52 -89 -43 Q-87 -38 -78 -33 "
                      "C-87 -34 -104 -49 -101 -36 Q-93 -20 -78 -14 "
                      "Q-96 -21 -91 -10 Q-84 3 -65 7 Q-55 15 -48 21 "
                      "Q-60 27 -77 25 C-91 25 -93 36 -83 37 "
                      "Q-48 42 -31 37 L10 26 Q2 -2 0 -23Z",
                      wash(-72,-35,-81,31,W,SKIN,0xECD7D7),3.1)
                hair(c,(-89,-42,-77,-27,-56,-25,-38,-24),K,3.1,2)
                hair(c,(-79,-15,-67,-12,-61,-9,-47,-10),K,2.6,2)
                hair(c,(-69,6,-63,8,-58,8,-48,6),K,2,1)
                hair(c,(-49,22,-39,22,-33,15,-31,10),INK,2.3,2)
                hair(c,(-28,-12,-25,5,-15,18,5,20),INK,1.8,1,152)
                hair(c,(-1,-25,7,-22,12,7,9,29),INK,5,2)


def _plate(c,t,twist):
    steel=wash(-53,-115,-238,246,W,0xD9DCDD,0x969FA2,0x777D82)
    shape(c,"-114 -76 Q-285 -66 -225 205 Q-167 277 -73 223 "
          "Q57 168 97 89 L-34 21Z",steel,3)
    peak = 106-21*twist
    shape(c,f"-98 -31 Q-66 49 11 93 Q117 {peak-57} 182 {peak+9} Q142 {peak-4} 86 158 "
          "Q-1 253 -136 143",steel,2,0x6E686E)
    hair(c,(181,peak+19,169,peak-77,43,265,-126,151),K,15,2)
    hair(c,(180,peak+10,147,peak-43,94,151,41,151),K,6,2,201)
    hair(c,(166,peak,134,peak-11,107,105,48,127),W,8,2,186)
    hair(c,(100,90,1,75,77,168,-63,170),0x69666E,6,2)
    shape(c,"-94 -17 Q-201 84 -178 111 Q-262 15 -199 -104 "
          "Q-173 -152 -141 -136 Q-148 -64 -94 -17",steel,3,0x4B474D)
    hair(c,(-143,-138,-203,-150,-258,-15,-204,61),K,12,2)
    hair(c,(-153,-119,-199,-91,-166,-72,-201,-33),0x88868C,6,2)
    hair(c,(-216,202,-170,159,-148,239,-92,208),0x69656D,2.3,2)
    hair(c,(-111,17,-87,137,-72,134,12,106),INK,11,2)
    # The charm swings wider than the breastplate.
    x = -296+43*twist
    y = 64+24*sin(8*t)
    mark(c,f"-67 0 Q-95 20 -166 22 Q-241 27 {x} {y} Q-168 168 -46 130",0x4E4A51,3)
    oval(c,x,y,18,15,0xCBCBCB)
    oval(c,x,y,18,15,INK,194,3)
    with place(c,-162,82,1,67):
        mark(c,"0 -29 Q28 -37 19 -11 L3 24 Q-5 31 -8 18 L-22 -13 Q-18 -37 0 -29",W)
        hair(c,(-19,-7,11,-37,21,-27,3,28),W,14,2,183)


def dive(c,n):
    t=n/30
    twist=key(n,(3239,0),(3245,.08),(3251,1),(3255,.8),(3258,.25))
    x=key(n,(3228,753),(3232,1001),(3239,918),(3245,900),(3252,888),(3258,1147))
    y=key(n,(3228,297),(3233,286),(3244,245),(3251,151),(3257,217))
    s=key(n,(3228,1.79),(3233,1.67),(3238,1.18),(3246,1.06),(3252,1.02),(3258,1.19))
    with place(c,x+33*twist,y,s,-1.2*twist):
        _streamers(c,t,twist)
        _train(c,t,twist)
        _trailing_arm(c,twist)
        with place(c,0,-25*twist):
            _leading_arm(c,twist)
            _plate(c,t,twist)
        hair(c,(-155,-119,-182,-80,-201,11,-163,55),W,9,2,158)
        hair(c,(-198,30,-176,76,-124,-1,-126,-21),INK,3,1,156)
        hair(c,(-195,181,-143,223,-162,163,-63,237),INK,4,2,113)
        hair(c,(124,105,91,92,65,171,39,175),W,9,2,171)
        with place(c,0,-25*twist):
            _forearm(c,twist)
        with place(c,0,0,1,key(n,(3230,12),(3236,16),(3240,19))+3*twist):
            face(c,t,glow=1,fierce=1,wind=.86,yaw=-.1,look=-.25)
        for j in range(8):
            shift=12*sin(j*2+n*.31)
            tone=PRISM[j%5]
            hair(c,(-162,-159+shift,-115,-79,67,-197,77,-108+shift),tone,44,2,106)
            hair(c,(174,-52+shift,151,-108,149,-160,59,-101+shift),tone,39,2,136)
            hair(c,(62,-144,144,-216+shift,282,-67,224,58+j*12),tone,54,2,104)
        bloom(c,0,-141,147,W,96)


def flight_path(n):
    """Shared position and attitude of the flyer and the light at her wrist."""
    t=n/30
    x=key(n,(3258,201),(3266,142),(3287,352),(3299,389),(3313,400),(3324,439))
    y=key(n,(3258,439),(3267,486),(3285,395),(3299,369),(3313,338),(3324,316))
    scale=key(n,(3258,1.13),(3269,.53),(3296,.51),(3313,.54))
    return x, y, scale, -24+4*sin(7*t)


def radiance_origin(n):
    x,y,s,roll = flight_path(n)
    a = radians(roll)
    return x+s*(65*cos(a)-2*sin(a)), y+s*(65*sin(a)+2*cos(a))


def departure(c,n):
    """Reverse angle. The arm extends ahead, while the hem still trails behind."""
    t=n/30
    x,y,scale,roll = flight_path(n)
    for i in range(39):
        u = i/38
        xx = x-u*(x+122)
        yy = y+u*(597-y)+41*u*sin(12*u-5*t)+26*u*sin(19*u-5*t)
        r = (24+42*u)*(1+.34*sin(14*u+4*t))
        bloom(c,xx,yy,r,PRISM[i%5],73)
        bloom(c,xx,yy,r*.78,0xFFE6B9,224)
    for i in range(5):
        d = 27*cos(t*6+i)
        hair(c,(x,y,x-132,y+61+d,x-243,y+142,-151,627+d),PRISM[i],16,2,54)
    with place(c,x,y,scale,roll):
        bloom(c,0,0,131,0xFFE99B,164)
        shape(c,"-73 16 Q-145 65 -164 39 L-191 28 Q-182 16 -166 17 "
              "Q-139 -9 -73 16",INK,3)
        shape(c,"-34 16 Q-63 77 -159 33 Q-75 23 -135 -21 Q-129 -61 -82 -24 "
              "Q-60 6 -34 -14Z",wash(-89,-38,-73,36,0xD2D3D0,CLOTH),2)
        hair(c,(-30,12,-65,12,-83,38,-129,13),INK,3,2)
        shape(c,"-34 -10 L12 -9 L31 10 Q6 22 -37 14Z",CLOTH,2)
        shape(c,"-37 -14 L-29 -11 L-36 14 L-42 12Z",W,1)
        shape(c,"8 1 L57 -2 L66 6 L10 13Z",SKIN,2)
        shape(c,"30 10 L53 -3 L56 7Z",K,2)
        shape(c,"57 -1 L177 3 L62 7 L56 11 L53 -5Z",0xBF6558,1.5)
        # A pale wrist separates from the dark sleeve even on the far side.
        shape(c,"46 -2 L54 -4 C56 -10 62 -9 63 -5 Q69 -6 69 -2 L68 6 "
              "Q64 12 59 9 L53 11 L46 8Z",SKIN,1.65)
        mark(c,"54 -4 Q59 -1 62 2 M63 -5 L63 -1 M60 9 L60 6",K,1.25)
        hair(c,(45,-2,49,1,47,8,44,10),W,2,1)
        oval(c,4,-14,23,16,SKIN)
        hair(c,(-134,8,-160,-33,-114,-65,-84,-41),K,3,2)
        hair(c,(-27,19,-61,29,-71,54,-137,26),K,4,2)
        hair(c,(-83,1,-122,-8,-117,-24,-105,-31),W,6,2,189)
        with place(c,9,-14,1,9*sin(t*6)):
            shape(c,"-14 0 Q-6 -29 25 -14 L33 -5 L26 -4 Q31 6 20 13 L1 9Z",SKIN,1.6)
            mark(c,"17 -7 L27 -4 L21 -2Z",K)
            oval(c,7,10,2.8,3,RED)
            shape(c,"8 3 L-12 -13 Q-12 1 5 8",SKIN,1.7)
        for i in range(5):
            d=11*sin(t*8+i*.4)
            hair(c,(13,-18,1,-46,-26,28+d,-76,-42+d),PRISM[i],23-i*2,2)
        hair(c,(25,-18,16,-51,-31,5,-51,-47),INK,2.4,2)
        hair(c,(14,-11,-1,-23,-33,27,-78,-33),INK,3,2)
        for j in range(6):
            dy=sin(7*t+j*.47)*11
            hair(c,(7,-33,-23,-71+dy,-61,dy,-104,-72+dy),PRISM[(j+2)%5],16,2,207)
            hair(c,(13,-33,-26,-63+dy,-53,dy,-91,-65+dy),INK,1.8,2,147)
