"""Nian from the sickbed to the valley. Distances are in the standing drawing."""

from dataclasses import dataclass
from math import atan2, cos, degrees, hypot, pi, radians, sin

from xcm.engine.brush import place, key, ease
from .parcels import stack
from .nian import _locks
from .portrait import face
from .village_head import View, mane, portrait
from .strokes import K, W, bloom, hair, mark, shape, oval, wash

INK = 0x28252E
SKIN = 0xFFFAF6
CLOUD = 0x88848A


@dataclass(frozen=True)
class Stance:
    # Head is the origin. The clavicle and the pelvis are independent lines.
    shoulder: tuple[float,float]
    hips: tuple[float,float]
    slope: float
    elbows: tuple
    wrists: tuple
    hem: float = 0

    def socket(self,side):
        x,y = self.shoulder
        return x+54*side,y+side*self.slope+12


def _skirt(c,pose):
    with place(c,*pose.hips):
        sweep = pose.hem
        shape(c,f"-34 2 C-81 74 -46 98 {-117+sweep} 273 "
              f"Q{sweep} 319 {139+sweep} 282 C75 160 80 81 34 0Z",
              wash(-59,37,86,212,INK,0x625D62,INK),2.1)
        for side in (-1,1):
            with place(c,flip=side<0):
                k = sweep*side
                shape(c,f"13 6 C31 94 {44+k} 179 {33+k} 302 "
                      f"Q{83+k} 262 {144+k} 298 C{93+k} 211 78 62 34 -2Z",
                      wash(24,4,99,241,0x68767A,0x849797,0x59696C),2.4)
                hair(c,(6,12,26,115,31+k,159,22+k,277),K,5,2,188)
                hair(c,(38,14,79,116,68+k,206,119+k,261),INK,4,2,161)
                hair(c,(29,28,32,93,65+k,201,79+k,240),W,6,1,37)


def _bodice(c,pose,wound):
    sx,sy = pose.shoulder
    hx,hy = pose.hips
    with place(c,sx,sy):
        x,y = hx-sx,hy-sy
        d = pose.slope
        cloth = wash(-47,23,24,y+7,W,0xBBC3C6,0x788587)
        outline = (f"{-sx-11} {18-sy} Q-14 -4 -17 0 Q-26 4 -56 {-d} "
                   f"C-44 49 {-48+.68*x} {y-50} {x-34} {y+5} Q{x} {y+29} {x+34} {y+4} "
                   f"C{x+39} {y-41} {44+.22*x} 64 56 {d} Q26 5 15 -3 "
                   f"Q{15-.5*sx} {32-sy} {12-sx} {14-sy}Z")
        shape(c,outline,W if wound else cloth,1.7)
        if wound:
            for j in range(5):
                v = .37+.136*j
                a,b = x*v,y*v
                r = 47-12*v
                hair(c,(a-r,b-d,a-23,b+10,a+19,b+8,a+r,b+d-8),INK,2.1,2)
            shape(c,f"-37 {-d} Q-38 18 1 58 L13 38 Q-16 14 -17 0Z",W,1.1)
            shape(c,f"54 {d} Q4 -14 {-39+.67*x} {y*.49} L{-37+.72*x} {y*.72} "
                  f"Q3 28 64 {d+2}Z",W,1.7)
            hair(c,(53,d+1,22,9,-28,37,-37+.62*x,y*.63),INK,2,2)
            hair(c,(-27,-d,-23,19,-11,25,3,39),CLOUD,1,2)
            return
        for side in (-1,1):
            with place(c,flip=side<0):
                slope = side*d
                mark(c,f"0 10 Q1 -4 {12-side*sx*.3} -14 L16 -4 Q11 7 0 10",0x625E65)
                shape(c,f"18 0 Q47 {4+slope} 75 {-10+slope} "
                      f"Q79 {1+slope} 64 {14+slope} Q51 {40+slope} 24 36",
                      wash(33,-8,57,38,W,0xCFD2D5,0xACB3B6),1.1)
                hair(c,(74,slope-10,55,0,68,35+slope,23,36),K,5,2)
                hair(c,(47,slope+2,31,13,65,13,32,28),CLOUD,1.7,2)
                hair(c,(24,1,23,30,18+x*side*.4,60,x*side*.6,78),INK,1.1,1)
                hair(c,(16,4,16,26,14,33,x*side*.54,69),W,2,1,163)
        with place(c,x*.42,37,.93,-degrees(atan2(x,y))):
            mark(c,"-1 -3 C-5 -11 -16 -6 -10 3 L0 23 L9 4 Q17 -9 4 -6Z",W)
            for j in (-1,1):
                hair(c,(0,5,j*17,-16,j*14,3,j*7,12),W,2,2,219)
            oval(c,0,44,6.6,8,0xBAB8B6)
            oval(c,0,44,6.6,8,INK,165,1)
            hair(c,(15,41,23,30,35,22,41,34),CLOUD,1.5,2)
            hair(c,(15,50,22,42,26,39,37,40),CLOUD,1.4,2)
        with place(c,x,y,1,-d*.85):
            shape(c,"-36 -13 Q-18 -10 0 8 Q14 -9 36 -15 L34 5 "
                  "Q16 11 1 27 Q-15 11 -34 6Z",W,2)
            for side in (-1,1):
                with place(c,flip=side<0):
                    mark(c,"3 17 L30 2 L30 -6 L14 2 L13 7 L24 1 L24 4Z")
                    hair(c,(5,9,10,0,23,-8,36,-11),INK,1.6,1)


def _segment(c,a,b,upper,wrap=False,braced=False):
    x,y = a
    dx,dy = b[0]-x,b[1]-y
    length = max(1,hypot(dx,dy))
    with place(c,x,y,1,-degrees(atan2(dx,dy))):
        u = length*.42
        if upper:
            shape(c,f"-12 3 C-11 -15 9 -21 13 -2 Q14 {u} 11 {length} "
                  f"Q0 {length+17} -11 {length} C-12 {u+11} -15 {u} -12 3Z",
                  wash(0,0,3,length,0xE4CBC2,SKIN,W),1.65)
            hair(c,(-12,2,-16,u,-10,length-19,-10,length),INK,2,2)
            if wrap:
                shape(c,f"-13 {u*.6} Q-1 {u*.8} 13 {u*.6} L11 {length-9} "
                      f"Q1 {length-4} -11 {length-9}Z",W,1)
                for j in range(4):
                    h = u*.66+(length*.67-10)*j/4
                    hair(c,(-12,h,-4,h+6,6,h+3,12,h+2-j*2),INK,1.7,2)
            return
        cuff = wash(-11,3,13,length,0x71676A,0x201C24,K,0x4A4549)
        if braced:
            # The elbow faces the viewer during the take. Shorten the seam as
            # the forearm foreshortens, keeping a rounded cap under the wrap.
            cap = min(17, .26*length)
            shape(c,f"-12 0 C-12 -14 11 -16 12 0 Q14 {u} 8 {length+4} "
                  f"L-8 {length+4} Q-15 {u} -12 0Z",cuff,1.55)
            hair(c,(-11,1,-6,3,-1,cap,1,cap+1),0x887D83,3.1,1)
            hair(c,(11,1,6,3,3,cap,0,cap+1),K,2.6,2)
            hair(c,(-9,0,-11,u,-6,length*.9,-8,length),W,2.4,2,129)
            hair(c,(-8,length-3,-2,length,6,length-4,9,length-7),W,1.8,1,168)
            return
        shape(c,f"-10 -3 Q0 -16 11 -4 Q16 {u} 8 {length+4} "
              f"L-8 {length+4} Q-16 {u} -10 -3Z",W if wrap else cuff,1.65)
        if wrap:
            for v in (.15,.36,.58,.82):
                hair(c,(-11,v*length,1,v*length+6,4,v*length+6,12,v*length-3),INK,1.6)
        else:
            mark(c,"-11 1 Q-1 9 0 19 Q6 4 11 0 Q10 -14 -6 -12Z",SKIN)
            hair(c,(-10,1,-5,4,-1,10,0,19),K,2.2,2)
            hair(c,(11,2,4,5,1,15,0,19),K,1.9,2)
            hair(c,(-10,8,-10,u,-4,length-10,-8,length),W,1.6,2,119)
            hair(c,(-9,length-6,1,length-1,7,length-8,10,length-14),W,1.8,1,185)


def _ascent_hand(c, closed):
    if closed:
        shape(c,"-7 -2 C-11 9 -27 9 -19 16 Q-15 18 -10 14 "
              "C-15 27 -8 30 -4 26 Q2 30 6 26 Q12 25 11 17 L7 -2",
              SKIN,1.5,INK)
        hair(c,(-19,13,-11,17,-9,7,-3,10),INK,2)
        hair(c,(-5,27,-7,22,-5,18,-2,17),INK,1.6)
        hair(c,(4,26,2,23,3,21,6,17),K,1.6)
        return
    shape(c,"-7 -2 Q-16 14 -13 27 Q-9 30 -6 16 L-5 37 Q-4 47 0 39 "
          "Q4 49 6 36 Q10 41 11 26 Q14 17 7 -1Z",SKIN,1.35)
    hair(c,(0,42,-2,38,-1,24,-1,18),K,1.25)
    hair(c,(6,36,6,34,5,27,4,19),K,1.2)
    hair(c,(9,30,9,25,8,20,7,17),K,1)


def _hanging(c,tuck):
    """Let the small fingers curl first as the hand turns in towards the waist."""
    k=tuck
    skin=wash(-8,-2,5,39,0xE3CDC6,SKIN,W,0xEEE1DC)
    shape(c,"-6 -2 Q-7 3 -10 8 C-14 15 -18 24 -15 25 "
          f"Q-12 27 -10 21 L-8 18 Q-10 27 {-8+4*k} {36-9*k} "
          f"C{-7+4*k} {43-9*k} {-4+6*k} {43-12*k} {-4+5*k} {37-12*k} "
          f"Q{-3+5*k} {47-13*k} {5*k} {42-13*k} L{1+4*k} {38-12*k} "
          f"Q{3+5*k} {44-13*k} {5+4*k} {37-12*k} L{6+2*k} {32-10*k} "
          f"Q{9+2*k} {37-11*k} {10+2*k} {29-10*k} "
          "Q13 21 10 13 Q9 8 6 -2",skin,1.24,INK)
    hair(c,(-4+5*k,38-11*k,-4+4*k,33-9*k,-6,28-7*k,-3,21-6*k),INK,1.17,1)
    hair(c,(1+4*k,39-12*k,1+5*k,30-10*k,0,25-7*k,2,20-5*k),INK,1.11,1)
    hair(c,(6+2*k,32-10*k,7+2*k,29-10*k,5,25-8*k,6,18-3*k),INK,1.07,1)
    hair(c,(-11,21,-6,16,-7,12,-5,11),INK,1.24)
    hair(c,(8,4,8,13,13,15,11,24-4*k),K,1.63,1)
    hair(c,(-6,3,-2,10,-4,14,1,17),0xBE9C96,1,0,132)


def _candy(c,n):
    """Only the skewer. The child and Nian wrap different hands around it."""
    with place(c,0,0,1,key(n,(1785,-12),(1787,-7),(1793,18),(1804,13))):
        mark(c,"0 -98 L0 12",0x664A43,2.3)
        for j in range(6):
            y=-22-13*j
            oval(c,0,y,6.1,7.2,wash(-6,y,6,y,0xB14950,0xED8E8A,0xC6545A))
            oval(c,-1.5,y-3,1.6,1.3,W,201)


def _take(c,n):
    # The palm rolls over the stick before the forearm turns up to the chest.
    _candy(c,n)
    angle=key(n,(1785,-17),(1787,-6),(1793,19),(1804,13))
    with place(c,angle=angle):
        # Thumb closes over the upper knuckle. Leave a narrow sliver of the
        # bamboo between the child's retreating palm and the little finger.
        curl=ease((n-1785)/3)
        shape(c,"12 -6 Q5 -15 1 -14 C-9 -17 -13 -11 -10 -7 "
              f"Q-14 -5 -11 0 Q-12 4 -8 6 Q-8 {13-3*curl} -1 11 "
              "Q5 12 9 7 L15 4",wash(7,8,-8,-5,0xDCB8AE,SKIN,W),1.4,INK)
        hair(c,(-10,-7,-8,-9,-3,-8,-1,-6),INK,1.48,1)
        hair(c,(-11,0,-8,-2,-4,-1,0,1),K,1.32,1)
        hair(c,(-8,6,-6,4,-2,5,1,6),INK,1.21,1)
        with place(c,5,-8,.93,-22*curl):
            shape(c,"7 1 Q3 -5 -1 -5 C-7 -7 -9 -3 -5 0 L-2 3 Q4 9 7 5",
                  wash(-6,-4,4,7,W,SKIN,0xDCB8AE),1.25,INK)


def _palm(c,spread):
    """Open the thumb last. Vary the web depths and let the wrist overlap the cuff."""
    k=spread
    shape(c,f"-7 3 Q-8 0 -10 -8 Q-12 -15 {-11-5*k} {-29-4*k} "
          f"C{-12-5*k} {-35-5*k} {-9-5*k} {-36-6*k} -8 -22 "
          f"L{-8-2*k} {-35-5*k} Q{-7-2*k} {-44-7*k} {-4-2*k} {-36-6*k} L-3 -24 "
          "L-2 -43 Q-2 -51 2 -47 Q4 -45 2 -24 "
          f"L{4+4*k} -40 Q{7+6*k} -48 {8+4*k} -39 "
          f"L{9+k} -25 Q9 -21 10 -15 Q{13+7*k} {-20-6*k} {15+8*k} {-17-4*k} "
          f"Q{16+9*k} {-15-2*k} {13+7*k} -14 Q13 -7 11 -3 L7 3 Q0 5 -7 3",
          wash(0,3,0,-45,0xE6CDC4,SKIN,W),1.24,INK)
    hair(c,(-9,-6,-8,-1,-5,1,-2,1),K,1.45)
    hair(c,(-6,-20,-3,-19,0,-21,5,-16),0x8E6D67,1.04,1,184)
    hair(c,(10,-15,6,-12,4,-10,4,-5),INK,1.22,1)
    hair(c,(-10,-13,-7,-15,-4,-10,0,-9),CLOUD,.92,1,128)


def _gesture(c,n,elbow,wrist,left,stop):
    # The wrist describes a very short arc in projection as the palm turns.
    axis=-degrees(atan2(wrist[0]-elbow[0],wrist[1]-elbow[1]))
    if stop and left and n<1836:
        roll=ease((n-1833)/2)
        with place(c,angle=8-30*roll,flip=True):
            c.scale(1-.37*roll,1-.11*roll)
            _hanging(c,.07+.23*roll)
    elif stop and left:
        lift=ease((n-1834)/6)
        give=ease((n-1850)/2)
        angle=key(n,(1836,132),(1838,54),(1840,16),(1850,13),(1852,81))
        with place(c,angle=angle):
            c.scale(.61+.39*ease((n-1836)/2),1-.43*sin(pi*lift)-.36*give)
            _palm(c,lift*(1-.72*give))
    elif left and 1780<=n<1785:
        turn=ease((n-1780)/4)
        with place(c,angle=axis*.77+34*turn,flip=True):
            c.scale(1-.18*turn,1-.47*turn)
            _hanging(c,turn)
    else:
        fold=key(n,(1765,0),(1774,.53),(1781,.54),(1793,0),(1833,0),(1839,.65))
        with place(c,angle=axis*.77,flip=left):
            _hanging(c,fold if not left else .07)


def _hamper(c,n):
    for x in (-52,-23,5,33,54):
        y = -5+5*sin(x)
        oval(c,x,y,16,14,wash(x,y-14,x,y+6,0xEDC3B8,0xC5807D))
        oval(c,x,y,16,14,K,212,1.3)
        hair(c,(x,y-12,x-6,y-2,x+3,y-18,x+8,y-18),INK,1.3)
    shape(c,"-86 0 Q-74 64 1 59 Q76 62 86 0Z",
          wash(-71,7,77,28,0x514B52,0xB9ABA9,0x887D7D,0x61585D),2.2)
    shape(c,"-89 -2 Q-26 -12 88 -3 L88 6 Q-8 -2 -89 8Z",0xA89B97,2)
    hair(c,(-88,6,-53,2,42,-3,89,6),K,4,2)
    for j in (-3,-2,2,3):
        with place(c,j*18,8,1,j*4):
            hair(c,(1,0,-2,11,3,21,0,27),K,1.3,1)
            for i in range(3):
                mark(c,f"-6 {4+i*6} L5 {3+i*6}",INK,1,130)
    stack(c, n)


def _grip(c,far,load):
    """Settle under the rim, passing the far thumb behind the wicker."""
    if far:
        shape(c,"-5 -7 C-18 -13 -24 0 -20 9 Q-17 18 -7 17 Q-3 22 11 18 "
              "Q16 16 15 13 C23 11 23 6 18 6 Q24 2 20 0 L9 1 Q2 1 -5 -7",
              wash(-17,3,15,12,0xE5C3BA,SKIN,W),1.38,INK)
        hair(c,(-12,-4,-7,5,7,8,20,1),INK,1.65,2)
        hair(c,(-13,6,-7,14,8,12,19,6),K,1.42,1)
        hair(c,(-9,13,-6,17,7,19,15,13),INK,1.26,1)
        return
    shape(c,"-7 -5 Q1 -9 7 -11 Q12 -11 21 -9 C25 -8 23 -4 18 -4 "
          "L12 -4 Q9 1 18 3 L32 6 Q40 8 34 11 Q31 12 24 11 "
          "Q35 13 32 16 Q29 18 25 17 Q31 22 24 21 L17 21 Q15 25 10 23 "
          "Q2 21 -3 12 L-9 6 Q-10 1 -7 -5",
          wash(-7,8,20,-15,0xE5CBC2,SKIN,W),1.27,INK)
    hair(c,(9,-6,9,-1,12,3,19,3),INK,1.43)
    hair(c,(11,6+2*load,15,10,21,10,29,11),INK,1.38,1)
    hair(c,(10,13,14,15,19,16,26,17),INK,1.22,1)
    hair(c,(20,21,15,21,12,19,9,18),INK,1.19,1)
    hair(c,(-7,7,-1,12,1,20,10,23),K,1.71,1)


def _support(load,side):
    x,y,angle = load
    a = radians(angle)
    return x+side*53*cos(a)-40*sin(a),y+side*53*sin(a)+40*cos(a)


def _actor(c,n,pose,*,tilt=0,yaw=0,blink=0,gaze=0,look=.35,smile=0,mouth=0,
           wound=False,load=None,candy=False,stop=False,glow=0,wind=0,
           pitch=0,lag=0,surprise=0):
    t=n/30
    head_size = .356 if glow else .365 if wound else .39
    with place(c,0,0,head_size,tilt):
        if glow:
            _locks(c,t,wind,glow,True,yaw)
        else:
            mane(c,t,yaw,lag,wound)
    if glow:
        _wind_lift(c,n,pose)
    elif not wound:
        _skirt(c,pose)
    for side,elbow in zip((-1,1),pose.elbows):
        _segment(c,pose.socket(side),elbow,True,side<0 and not glow)
    if not glow:
        # Join the nape under the ear to the collar, even in full profile.
        turn = sin(radians(yaw))
        pivot = 9*turn
        sx,sy = pose.shoulder
        skin = wash(0,14,0,sy,0x766E78,0xD6C8C9,W)
        shape(c,f"{pivot-13} 3 Q{pivot-12} {sy*.72} {sx-16} {sy+1} "
              f"L{sx+16} {sy+1} Q{pivot+14} {sy*.71} {pivot+13} 4Z",skin,1.2)
    _bodice(c,pose,wound)
    if not glow:
        mark(c,f"{pivot-12} 3 Q{pivot-11} {sy*.72} {sx-15} {sy-1} "
             f"Q{sx} {sy+3} {sx+14} {sy-2} Q{pivot+13} {sy*.71} {pivot+12} 4Z",skin)
    with place(c,0,0,head_size,tilt):
        if glow:
            _locks(c,t,wind,glow,turn=yaw)
            face(c,t,blink=blink,gaze=gaze,look=look,glow=glow,scars=wound,
                 smile=smile,mouth=mouth,wind=wind,yaw=yaw,pitch=.6*look)
        else:
            portrait(c,t,View(yaw,pitch),lag,blink,gaze,look,smile,mouth,wound,surprise)
    for i,(elbow,wrist) in enumerate(zip(pose.elbows,pose.wrists)):
        _segment(c,elbow,wrist,False,wound,braced=not (glow or wound))
        if load:
            continue
        with place(c,*wrist):
            if i==0 and candy:
                _take(c,n)
            elif glow:
                a = -degrees(atan2(wrist[0]-elbow[0],wrist[1]-elbow[1]))
                if i==0:
                    with place(c,angle=24+3*sin(.19*n)):
                        hair(c,(0,11,-4,58,2,114,-9,218),0x7D4038,17,2)
                        hair(c,(-5,16,-5,84,-3,137,-12,211),0xCA745D,5,2)
                with place(c,0,0,1,a*(.61 if i==0 else 1.24),flip=i==0):
                    _ascent_hand(c,i==0)
            else:
                _gesture(c,n,elbow,wrist,i==0,stop)
    if load:
        with place(c,*load[:2],1,load[2]):
            _hamper(c,n)
            for side in (-1,1):
                with place(c,side*53,40,1,side*-8,flip=side>0):
                    # Foreshorten the fingers wrapping around the receding wall.
                    c.scale(1-.28*max(0,side*load[0]/42),1)
                    _grip(c,side>0,ease((n-1853)/4))


def _wake_turn(n):
    # Pass profile to look away. The return accelerates through the cheek,
    # then slows as the eyes meet the viewer again.
    return key(n,(1598,-10),(1622,-4),(1627,-7),(1630,-18),(1634,-23),
               (1644,-79),(1645,-82),(1647,-98),(1650,-107),(1653,-106),
               (1669,-15),(1681,-4),(1718,0))


def waking(c,n):
    # The eyes seek the window first. The shoulders catch up to the neck.
    twist = -sin(radians(_wake_turn(n-3)))
    lift = ease((n-1598)/36)
    rise = ease((n-1660)/59)
    x = key(n,(1598,934),(1623,941),(1633,878),(1637,862),(1643,798),(1654,789),
            (1664,782),(1688,760),(1718,742))
    y = key(n,(1598,393),(1624,354),(1636,301),(1643,277),(1654,278),
            (1666,276),(1718,279))
    sx = 2+14*twist
    sy = 30+21*lift+1.8*sin(n*.13)
    left = (-53-19*twist-11*rise,119+25*lift+27*twist)
    right = (90+17*twist,113+38*lift)
    pose = Stance((sx,sy),(4+49*twist,sy+134),5-13*twist,
                  (left,right),((-34+49*lift,212),(151-14*lift,242)))
    with place(c,x,y,1.52-.05*lift-.35*rise):
        _actor(c,n,pose,wound=True,yaw=_wake_turn(n),lag=_wake_turn(n-4),
               tilt=key(n,(1598,-5),(1617,-3),(1635,-10),(1643,-10),(1650,-8),
                        (1655,-8),(1660,-9),(1667,-10),(1693,-11)),
               pitch=key(n,(1598,13),(1628,9),(1645,3),(1653,0),(1666,9),(1696,4)),
               blink=key(n,(1622,1),(1624,.49),(1627,.47),(1629,0),(1646,0),(1651,1),(1654,1),(1659,0)),
               gaze=key(n,(1620,-.23),(1632,-.85),(1645,-.61),(1657,-.5),(1668,.18),(1692,.41)),
               look=key(n,(1620,.69),(1636,.29),(1657,.05),(1684,.08)),
               mouth=key(n,(1617,0),(1628,.34),(1645,0),(1676,.3)))


def sweet_pose(n):
    recoil = key(n,(1765,0),(1773,1),(1783,1),(1791,0))
    take = key(n,(1778,0),(1785,.435),(1787,.445),(1793,1))
    interest = key(n,(1734,0),(1747,1),(1765,1),(1772,.07),(1787,0))
    s = key(n,(1719,1.06),(1747,1),(1819,.92))
    breath = 2*sin(n*.17)
    sx,sy = 8*interest-6*recoil,60+breath-3*recoil
    hx,hy = 16*interest-11*recoil,174-4*recoil
    left = (-71+sx+11*take,170+14*take+8*sin(take*pi))
    right = (74+31*recoil,170-33*recoil)
    arc = sin(take*pi)
    pose = Stance((sx,sy),(hx,hy),-4*interest-5*recoil,(left,right),
                  ((-102+sx+92*take-7*arc,273-140*take-20*arc),(99-57*recoil,273-68*recoil)),
                  18*sin(n*.12)-41*recoil)
    return 645-5*interest+24*recoil,197+breath+7*recoil+7*ease((n-1785)/9),s,pose,interest,recoil,take


def sweet_contact(n):
    x,y,s,pose,*_ = sweet_pose(n)
    u,v = pose.wrists[0]
    return x+s*u,y+s*v


def _sweet_turn(n):
    return key(n,(1728,0),(1733,-7),(1746,-11),(1765,-12),(1772,-8),(1785,-7),(1793,2),(1819,0))


def courtyard(c,n):
    x,y,s,pose,interest,recoil,take = sweet_pose(n)
    with place(c,x,y,s):
        _actor(c,n,pose,tilt=-2*interest+2*recoil+take,yaw=_sweet_turn(n),lag=_sweet_turn(n-4),
               pitch=4+6*interest+5*take, surprise=.78*recoil,
               gaze=key(n,(1729,0),(1739,-.82),(1766,-.74),(1776,-.41),(1784,-.38),
                        (1790,.23),(1799,0)),look=.21+.31*interest+.55*recoil+.63*take,
               blink=key(n,(1766,0),(1769,.32),(1771,0),(1787,0),(1789,.43),(1791,0)),
               candy=n>=1785,smile=ease((n-1787)/8),mouth=(.54+.3*recoil)*(1-ease((n-1787)/5)))


def _basket_weight(n):
    # Give way at the hips, with a small counterturn over the near shoulder.
    lean = key(n,(1822,0),(1834,0),(1842,-.42),(1848,-.38),(1856,-.12),(1889,0),
               (1899,.15),(1903,.77),(1912,.75),(1917,-.12),(1926,-.08),(1931,-.83),
               (1950,-.69),(1955,-.22),(1971,-.24),(1976,.23),(2009,-.2))
    bow = key(n,(1899,0),(1903,1),(1912,1),(1917,0),(1926,0),(1931,.93),(1950,.91),
              (1955,.15),(1970,.15),(1975,1.15),(1988,1.15),(1995,.22))
    xoff = key(n,(1853,42),(1861,35),(1881,29),(1897,0),(1911,-7),(1929,11),(1949,10),(1979,3))
    height = key(n,(1853,121),(1861,125),(1901,128),(1910,109),(1926,131),(1980,112))
    angle = key(n,(1853,-13),(1861,-9),(1881,-12),(1895,0))
    # The elbow on the donor's side drops as Nian turns to accept the cloth.
    bow_angle = key(n,(1916,0),(1928,0),(1929,1),(1949,1),(1955,0))
    load = xoff,height+3*sin(n*.34)-12*bow_angle,angle+8*lean+17*bow_angle+1.3*cos(n*.24)
    return lean,bow,load


def basket_pose(n):
    lean,bow,rim = _basket_weight(n)
    lift = key(n,(1833,0),(1840,1),(1850,1),(1856,0))
    size = key(n,(1821,.92),(1889,.88),(1902,.8),(1950,.74),(2009,.69))
    x = key(n,(1821,654),(1834,652),(1842,610),(1848,611),(1856,615),(1883,620),
            (1899,651),(1903,609),(1912,608),(1917,644),(1926,644),(1931,679),
            (1950,679),(1956,649),(1978,643),(2009,646))
    y = key(n,(1821,238),(1836,238),(1842,241),(1850,240),(1857,253),(1880,252),(1897,249),(1929,246),(1999,239))
    sx,sy = 6*lean,57-8*bow
    hx,hy = 28*lean,176-24*bow
    catch = key(n,(1850,0),(1851,.47),(1852,.95),(1853,1))
    load = None
    if n>=1853:
        load = rim
        wrists = tuple(_support(load,i) for i in (-1,1))
    else:
        rest = ((-95+50*lift+10*sin(pi*lift),275-146*lift),(95+14*lift,275-111*lift))
        contact = _basket_weight(1853)[2]
        rim = tuple(_support(contact,i) for i in (-1,1))
        wrists = tuple((u+(a-u)*catch,v+(b-v)*catch)
                       for (u,v),(a,b) in zip(rest,rim))
    up = lift+(1-lift)*catch
    brace = key(n,(1928,0),(1929,1),(1950,1),(1955,0))
    pose = Stance((sx-10*brace,sy),(hx-14*brace,hy),6*lean+16*brace,
                  ((sx-72-6*(up-catch)-25*brace,171-15*up-3*catch-21*brace),(sx+78+5*up,170-28*up)),
                  wrists,48*lean+11*sin(n*.13))
    return x+8*brace,y+bow*(39-13*brace)+2*sin(n*.18)+7*ease((n-1853)/4),size,pose,lean,bow,lift,load


def _basket_turn(n):
    return key(n,(1833,3),(1840,12),(1851,12),(1856,7),(1882,6),(1892,-6),
               (1906,-13),(1912,-11),(1917,14),(1926,15),(1932,7),(1950,8),
               (1956,-11),(1971,-12),(1982,1))


def procession(c,n):
    x,y,size,pose,lean,bow,lift,load = basket_pose(n)
    with place(c,x,y,size):
        _actor(c,n,pose,tilt=key(n,(1834,0),(1843,2),(1856,4),(1881,2),(1899,-3),
               (1903,-14),(1912,-14),(1917,2),(1928,2),(1929,25),(1950,21),(1955,-5),
               (1971,-5),(1976,9)),yaw=_basket_turn(n),
               lag=_basket_turn(n-4),pitch=key(n,(1833,1),(1840,5),(1849,5),(1857,13),
               (1888,10),(1899,4),(1903,15),(1912,15),(1917,1),(1926,1),(1932,13),
               (1950,14),(1955,-3),(1970,-3),(1976,22)),
               gaze=key(n,(1829,0),(1836,.79),(1844,.41),(1854,.03),(1888,.08),
                        (1895,-.62),(1907,-.31),(1917,.52),(1924,.64),(1931,.3),
                        (1949,.22),(1955,-.47),(1987,-.45)),
               look=key(n,(1831,-.14),(1839,.34),(1847,.36),(1855,.86),(1883,.81),
                        (1898,.27),(1904,.84),(1912,.84),(1917,.19),(1927,.12),
                        (1931,.84),(1949,.81),(1955,-.05)),
               surprise=key(n,(1833,0),(1840,.93),(1851,.82),(1857,.52),(1888,.4),
                            (1896,.82),(1922,.67),(1944,.84),(1954,.68)),
               blink=key(n,(1851,0),(1853,.39),(1855,0),(1912,0),(1914,.53),(1916,0),
                         (1949,0),(1951,.42),(1954,0)),
               smile=key(n,(1835,.69),(1839,0)),
               mouth=key(n,(1835,0),(1841,.89),(1852,.71),(1857,.78),(1883,.72),(1894,.85)),
               load=load,stop=n>=1834)


def _wind_lift(c,n,pose):
    """The lining turns over first. Both shoes stay below the trailing skirt."""
    with place(c,*pose.hips):
        phase = (n-3122)*.19
        sweep = pose.hem
        shape(c, f"-26 -3 C-30 63 {-74+sweep} 99 {-76+sweep} 183 "
              f"Q{sweep} 219 {96+sweep} 184 Q67 112 27 2",
              wash(29,40,42,187,0x6F676E,0x392F3A,0x594F55),2.6)
        for side in (-1,1):
            # Hips hold level while the knees separate under the lifted silk.
            with place(c,flip=side<0):
                knee = 71+7*side+4*sin(phase+side)
                toe = 119+5*side+7*sin(phase-.91+side)
                h = 277+6*side+7*sin(phase-1.4+side)
                shape(c,f"2 22 Q{knee-14} 92 {knee+15} 156 Q{knee+16} 190 "
                      f"{knee-18} 183 L-27 66",wash(0,61,knee,181,0x918A90,W),2.1)
                shape(c,f"{knee-17} 173 Q{knee} 181 {knee+16} 166 "
                      f"L{toe+1} {h-26} Q{toe+32} {h-2} {toe+22} {h+1} "
                      f"L{toe-18} {h}Z",wash(knee,170,toe,h,0x493E47,K),2.8)
                hair(c,(knee+11,181,knee+15,208,toe-5,h-42,toe-3,h-21),CLOUD,7,2)
                hair(c,(toe+17,h-6,toe+9,h-2,toe+1,h-1,toe-12,h-7),W,9,2)
                # Follow the gust out from the belt, then fold the reverse edge over.
                z = 258+20*sin(phase+side)
                curl = 57+32*sin(phase-1.02+side)
                shape(c,f"18 -4 Q104 121 192 {curl} Q235 {curl-17} {z} {curl+8} "
                      f"Q{z-22} {curl+24} {z-16} {curl+75} "
                      f"Q131 {curl+53} 75 123 L14 58Z",
                      wash(21,28,z,137,0x57545E,0xB9B8BC,0x808E90),2.3)
                hair(c,(23,2,123,146,172,curl-22,z,curl+8),K,5,2)
                hair(c,(z-10,curl+28,159,curl+43,99,114,51,62),W,8,2,138)
        shape(c,f"-29 2 Q-35 73 {-98+sweep} 173 "
              f"C{-23+sweep} 135 {35+sweep} 224 {62+sweep} 203 "
              f"C{97+sweep} 139 57 81 24 1Z",
              wash(-31,62,19,198,0x443C44,0xACA6AB,0x4D444F),2.7)
        hair(c,(-32,4,-27,77,-91+sweep,103,-98+sweep,171),W,7,2,155)
        hair(c,(17,8,13,57,71+sweep,123,47+sweep,187),K,6,2,158)


def ascending(c,n,x,y,scale):
    lift = ease((n-3158)/22)
    drift = sin((n-3122)*.19)
    pose = Stance((0,60),(4,172),-4*lift,((-94,139),(88,136-6*lift)),
                  ((-137-10*lift,222+4*drift),(127+8*lift,201-12*lift)),31*drift)
    with place(c,x-9,y-6,scale*.88):
        bloom(c,0,-5,196,0xDC83FC,235)
        for i in range(11):
            with place(c,angle=-126+i*24):
                curl=32*sin(i*2.7+n*.17)
                hair(c,(0,0,-55,-77,70+curl,-133,curl,-202+27*sin(i*.89)),
                     0xD876F2 if i%3 else 0xF693C7,76,2,161)
        _actor(c,n,pose,glow=1,blink=1,wind=1)
