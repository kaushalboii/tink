"""The brief three-quarter view and the sweep past the underside of the jaw."""
from math import sin

from xcm.engine.brush import place

from .dentition import arch, tooth
from .lion import AMBER, BRASS, DUSK, SLATE, _curl, _eye, _horn
from .strokes import K, RED, W, bloom, hair, mark, shape, wash


def nostrils(c):
    shape(c,"-58 -12 Q-51 -33 -12 -17 Q0 -14 23 -21 C54 -29 62 -9 53 9 "
          "Q44 25 26 18 Q4 16 -9 26 Q-47 31 -58 -12Z",0x09070E,2.3)
    for x,y,s in ((-24,7,1),(32,1,.78)):
        with place(c,x,y,s,flip=x>0):
            mark(c,"2 17 Q16 -5 -2 -11 C-19 -16 -23 2 -11 4 "
                 "Q-5 -1 0 3 C-7 10 -20 10 -21 -4 C-19 -24 26 -15 2 17",
                 wash(-16,-11,3,8,0x938994,W,0xA4B2B5))


def quarter(c,t,opening):
    """The near cheek leads. Keep the other eye above the receding mouth corner."""
    lip = 207+opening*44
    coat = wash(-83,-97,43,119,0x27282F,0x52585B,0x74777B,0xA29F9F)
    # Both locks on the far side are seen behind the narrow side of the skull.
    with place(c,108,-42,.69,-26):
        _curl(c,t,2)
    with place(c,106,-84,.55,-66):
        _curl(c,t,1)
    with place(c,88,4,.79,-4):
        _horn(c)
    with place(c,-40,11,1.19,-10,True):
        _horn(c)
    shape(c,"-152 13 Q-148 -132 -53 -125 Q-8 -154 88 -109 "
          "Q133 -121 141 -75 C183 -25 155 -12 165 11 Q205 69 153 99 "
          "Q106 115 127 163 Q-16 210 -105 103 Q-200 87 -152 13",coat,3.5)
    with place(c,44,-19,1,-19):
        mark(c,"-7 -128 Q0 -60 8 -26 Q14 -7 0 1 Q-16 -3 -10 -45 Q-4 -74 -7 -128",RED)
        mark(c,"0 4 L8 13 L3 27 L-7 18Z",BRASS)
    hair(c,(27,-12,-14,-62,-48,-21,-53,-103),K,5,2)
    hair(c,(59,-22,61,-73,117,-37,97,-109),K,5,1)
    # The nearer ear opens backwards over the roots of the streaming mane.
    shape(c,"-120 -69 C-212 -98 -246 -11 -325 -63 "
          "C-287 -4 -235 27 -193 13 Q-155 33 -129 -10",
          wash(-173,-68,-166,23,0x22232B,0x535057,0x28242F),3)
    mark(c,"-279 -39 C-236 -5 -198 -56 -178 -23 C-163 -1 -195 11 -191 -10 "
         "C-198 4 -164 -13 -195 -23 C-208 -31 -234 7 -279 -39")
    hair(c,(-289,-40,-197,-67,-179,-103,-92,-57),K,17,2)
    with place(c,65,33,.97,-18):
        c.scale(.73,1)
        _eye(c,opening)
    with place(c,30,44,1.17,6,True):
        _eye(c,opening)
    bloom(c,-58,39,76,0xFFD47A,109)
    bloom(c,115,7,51,0xFFD47A,83)
    shape(c,"-136 65 Q-97 196 20 216 Q27 267 106 266 "
          "Q168 261 159 229 Q125 178 143 165 Q174 136 157 83Z",coat,3)
    mark(c,f"-100 89 Q-54 137 -39 157 Q-3 183 19 {lip-4} "
         f"Q79 {lip+16} 164 {lip} Q136 {lip-46} 166 95Z",K)
    shape(c,f"-14 140 Q41 111 141 117 C115 157 123 170 158 {lip-17} "
          f"Q118 {lip+6} 41 {lip-1} Q10 {lip-8} -14 140",
          wash(60,119,75,lip,0x30343C,0x6F8291,0xBDDBE0),3)
    shape(c,f"7 {lip-6} Q12 {lip-49} 60 {lip-43} Q96 {lip-53} 139 {lip-19} "
          f"L144 {lip+2} L11 {lip+8}",wash(55,lip-52,44,lip,0x86A4B0,0xCBE3DF),2)
    for x,h,offset,dx in ((148,37,-5,-13),(132,26,-2,-8),(109,25,1,-9),(80,27,5,-7),
                          (52,28,2,-10),(19,52,-13,-8)):
        tooth(c,x,lip+offset,dx,-h,21,far=x>136,curl=.21)
    shape(c,f"-74 137 Q-36 {lip+2} 22 {lip+16} Q147 {lip+48} 159 {lip-11} "
          f"C124 {lip-4} 32 {lip+21} -3 {lip-24} Q-25 160 -23 141",coat,3)
    # Two banks of teeth overlap. The rear corner is in the shadow of the cheek.
    for x,y,dx,h,w in ((-67,82,7,30,15),(-49,92,6,34,17),(-29,93,1,45,19),
                       (-7,104,9,65,25),(19,110,13,37,25),(52,111,9,30,24),
                       (80,109,10,27,22),(106,98,7,31,21),(132,92,4,40,21),(157,87,0,53,18)):
        tooth(c,x,y,dx,h,w+4,far=x<-34,curl=-.27 if x<89 else .33)
    # The lip runs over the roots, dipping under the nose in a broad S.
    shape(c,"-132 49 Q-130 87 -89 83 C-29 76 -21 130 43 125 "
          "C97 122 91 91 156 97 Q204 86 163 54 "
          "Q143 53 126 38 Q89 16 64 38 Q40 58 33 64 Q-44 67 -62 58",
          wash(-51,35,-26,122,SLATE,0x73777C,0xA9A6A6),0)
    hair(c,(-112,97,-53,47,-26,123,42,125),K,12,2)
    hair(c,(6,118,75,148,95,84,160,98),K,7,2)
    hair(c,(138,98,178,103,207,57,162,47),K,8,2)
    hair(c,(43,68,45,15,112,4,131,47),K,7,2)
    hair(c,(-73,52,-36,78,-3,60,36,83),0x352F35,5,2,120)
    with place(c,97,78,1,-6):
        nostrils(c)
    hair(c,(-143,52,-166,147,-65,121,-33,200),K,22,2)
    hair(c,(-145,91,-192,149,-98,169,-50,195),DUSK,64,2)
    hair(c,(-137,100,-127,127,-64,116,-23,178),K,14,2)
    hair(c,(-105,112,-87,175,-47,174,-12,214),K,17,2)
    hair(c,(-116,2,-94,25,-86,54,-55,51),0x9E6748,5,2)
    hair(c,(121,-43,168,-64,158,-124,130,-151),K,17,2)
    hair(c,(156,24,171,27,170,65,196,57),K,13,2)


def _arc(c,side,gape,lower):
    """Foreshorten each root on the arch under the lifted snout."""
    for x,y,z,w,h,sign in arch(42*side,lower,.21 if lower else .32):
        if z < -36:
            continue
        v = (179+42*gape if lower else 57) + y
        width = w*1.4
        x = (1.03 if lower else 1.22)*x + side*(31 if lower else 96)
        # The teeth at the very back recede into a thin grey row.
        rake = -1 if lower else 1
        length = (1.44 if h>34 else 1.1)*h
        dx = (-(.43 if lower else .51)*side-.11*sign)*length*rake
        tooth(c,x,v,dx,length*rake,width,far=z<10,curl=.34*side*rake)


def lifted(c,t,yaw,gape,lift):
    """Look up the throat as the animal sweeps across the camera."""
    s = abs(yaw)
    # Keep the ruff on the chest through the reversal. These roots belong
    # to the neck, so a turn through zero must not exchange the two sides.
    for j,(x,y,a,k) in enumerate(((-99,10,-22,1.12),(105,16,-13,1.09),
                                (-117,87,-26,1.12),(114,103,-32,1.02),
                                (-61,169,-56,.89),(64,184,-42,.87),
                                (-22,238,-6,.68),(27,243,-27,.56))):
        far = max(0,yaw*(1 if x>0 else -1))
        size = k*(1-.71*far)
        with place(c,x-93*yaw,y, size, (a+9*sin(t*5+j))*(-1 if x>0 else 1),x<0):
            _curl(c,t,j-.4,lift)
    with place(c,flip=yaw<0):
        for j,(x,y,a,scale) in enumerate(((-75,-77,67,1.52),(-111,-13,28,1.31),
                (-132,56,-3,1.24),(-108,105,-30,1.07),(-67,132,-57,.95),
                (-59,179,-31,.74))):
            with place(c,x,y,scale,a+8*sin(5*t+j)+14*lift,True):
                _curl(c,t,j-2,lift)
        with place(c,113-111*s,-53,1.18,-44):
            _curl(c,t,6,lift)
        cheek = wash(-124,43,96,123,0x2C2D35,SLATE,0x66676B,0xABAAAA)
        # Rear wall of the mouth narrows to the visible rim in profile.
        bottom = 192+42*gape
        lo,hi = -103+45*s,105+99*s
        left,right = -93+52*s,93+35*s
        shape(c,f"{lo-49} -49 C-224 33 -133 193 {left-43} {bottom-32} "
              f"Q{left+28} {bottom+22} {right} {bottom-21} "
              f"C{right-74*s} 104 {right+22} 132 {hi} 54 Q{hi+39} 24 {hi-26} -4 "
              f"Q26 -69 {lo-49} -49",cheek,4)
        # Palate, throat, tongue and lower lip remain in this order in depth.
        shape(c,f"{lo} 25 C{lo-25} 95 {lo-29} 177 {left} {bottom-4} "
              f"L{right} {bottom-13} C{right-74*s} 104 {right+22} 132 {hi} 54 "
              f"Q{hi-25} -26 {lo} 25",
              wash(54,41,27,233,0x2A2732,0x545764,0x7794A2,0xAFCDD3),4)
        hair(c,(lo-6,43,lo-27,89,lo-41,171,left,bottom-13),K,8,2)
        for i in range(4):
            hair(c,(lo+28,90+i*6,lo+12,119,lo+8,153,lo+26,170+5*i),0xACC1C1,4,2,50)
        shape(c,f"{left-17} {bottom-24} Q{left-35} {bottom-121} 12 {bottom-92} "
              f"Q{right-36} {bottom-107} {right} {bottom-13} "
              f"Q40 {bottom} {left-17} {bottom-24}",
              wash(0,bottom-104,0,bottom,0x81A5B4,0xBFD7DC,0xD9EAE8),2.6)
        _arc(c,s,gape,True)
        shape(c,f"{left-56} {bottom-78} C{left-29} {bottom-54} {left} {bottom-15} "
              f"{left+42} {bottom-19} Q{right-48} {bottom-31} {right+14} {bottom-6} "
              f"C{right+12} {bottom+17} {right-27} {bottom+9} {right-53} {bottom+8} "
              f"Q{left-22} {bottom+40} {left-56} {bottom-78}",cheek,3.7)
        hair(c,(left+33,bottom+2,27,bottom+7,63,bottom-8,right,bottom+2),W,7,2,135)
        if s>.63:
            for x in (-36,-18):
                tooth(c,x,52-x*.28,3,21*s,13,far=True)
        _arc(c,s,gape,False)
        # The upper lip hides the top of the arch. Only a sliver of brow
        # remains above it when the mouth faces the viewer.
        nose = 175*s
        shape(c,f"-143 31 Q-76 -142 {nose} -52 Q{hi+14} -61 {hi+33} 39 "
              f"Q{hi+31} 69 {hi-4} 50 Q{nose} 13 {nose-45} 34 "
              f"C{nose-77} 53 {lo+32} 24 {lo-2} 99 Q{lo-14} 138 -148 144",cheek,0)
        hair(c,(lo-5,128,lo-11,26,nose-49,42,nose-22,24),K,8,2)
        hair(c,(nose-35,27,nose+3,8,hi+6,43,hi+17,59),K,8,2)
        hair(c,(hi+13,55,hi+45,51,hi+34,1,hi-11,-16),K,7,1)
        with place(c,nose,-12,1,5*s):
            c.scale(.94,.84)
            nostrils(c)
        with place(c,-119,142,.53,-51,True):
            _curl(c,t,.48,lift)
        hair(c,(lo-33,58,lo-61,136,lo+1,163,left-13,bottom-4),0x41414A,19,2,127)
        hair(c,(lo-16,136,lo-35,162,lo,190,left-22,bottom-28),K,6,2,234)
        with place(c,28*s-57,-36,1,-11*s):
            shape(c,"47 -9 C-46 12 -112 -103 -198 -43 Q-131 -65 -98 1 "
                  "Q-57 54 47 -9",wash(-163,-38,-92,23,DUSK,SLATE),4)
            hair(c,(-109,-18,-36,84,-7,-68,-80,-30),K,11,2)
            hair(c,(-79,-33,-94,-1,-21,14,-75,-17),K,7,2)
            with place(c,10,7,.8,-59,True):
                _horn(c)
            mark(c,"-57 45 Q41 12 109 0 Q41 60 -57 45",K)
            mark(c,"-21 39 L51 19 Q26 50 -21 39",RED)
            mark(c,"-13 37 L42 26 Q24 40 -13 37",AMBER)
            hair(c,(-76,42,-33,37,58,3,66,11),BRASS,5,1)
            bloom(c,15,32,44,AMBER,129)
