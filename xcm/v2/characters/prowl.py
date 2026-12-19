"""Connected silhouettes for Nian's crouch, weight transfer, fall and pounce."""

from math import atan2, degrees, hypot, sin

from xcm.engine import canvas as sk
from xcm.engine.brush import place
from .strokes import K, W, hair, mark, shape, wash, bloom, path
from .lion import SLATE, BRASS

FOAM = 0x95DFE2


def _project(p, x, y, angle):
    transform = sk.Matrix.Translate(x, y)
    transform.rotate(angle)
    return sk.Path().addPath(p, transform)


def _spine(hip, stretch):
    """Both ends are round, even when the hips draw up under the rib cage."""
    x,y = hip
    length = hypot(x,y)
    angle = degrees(atan2(-y,-x))
    narrow = 1-.31*stretch
    p = sk.Path().moveTo(82,-123)
    p.cubicTo(-34,-208,-length*.57,-78*narrow,-length+17,-111*narrow)
    p.cubicTo(-length-138,-133*narrow,-length-119,91*narrow,-length+7,98*narrow)
    p.cubicTo(-length*.64,77*narrow,-length*.5,169*narrow,6,153*narrow)
    p.cubicTo(161,151*narrow,166,-61,82,-123)
    return _project(p.close(),0,0,angle)


def _throat(anchor):
    """Lead the crest under the skull so the throat survives the high reverse."""
    x,y = anchor
    angle = degrees(atan2(y,x))
    d = hypot(x,y)
    p = sk.Path().moveTo(-53,-119)
    p.quadTo(-131,0,-58,118)
    p.cubicTo(22,162,d*.46,112,d,85)
    p.quadTo(d+88,-2,d,-106)
    p.cubicTo(d*.65,-103,6,-161,-53,-119)
    return _project(p.close(),0,0,angle)


def _limb(length, back, stretch):
    """Fold the knee forwards and the hock back, keeping the wrist at length."""
    bend = max(0,min(1,(361-length)/175))*(1-stretch)
    radius = 1-.38*stretch
    end = max(22,length-17)
    if back:
        knee = 36+35*bend
        hock = 35+23*bend
        p = sk.Path().moveTo(-88*radius,-47)
        p.cubicTo(-142*radius,end*.23,knee-77,end*.42,-hock-13,end*.66)
        p.cubicTo(-hock-19,end*.78,-34*radius,end*.88,-32*radius,end)
        p.lineTo(36*radius,end)
        p.cubicTo(17*radius,end*.79,9-hock,end*.8,knee+17,end*.53)
        p.cubicTo(knee+94*radius,end*.36,107*radius,-44,58*radius,-76)
        p.quadTo(-35*radius,-120,-88*radius,-47)
    else:
        elbow = 33+38*bend
        p = sk.Path().moveTo(-66*radius,-57)
        p.cubicTo(-132*radius,end*.16,-elbow-62*radius,end*.36,-elbow-34*radius,end*.61)
        p.quadTo(-35*radius,end*.81,-39*radius,end)
        p.lineTo(41*radius,end)
        p.cubicTo(15*radius,end*.63,93*radius,end*.45,76*radius,1)
        p.cubicTo(72*radius,-74,-38*radius,-105,-66*radius,-57)
    return p.close()


def _leg(x,y,offset,back,stretch,curl=0):
    dx,dy=offset
    length = hypot(dx,dy)
    angle = degrees(atan2(-dx,dy))
    arm = _project(_limb(length,back,stretch),x,y,angle)
    # A planted foot flexes at the wrist rather than rotating with the shin.
    turn = curl + angle*(.19+.71*stretch)
    size = (.90 if back else 1.04)*(1-.37*stretch)
    transform = sk.Matrix.Translate(x+dx,y+dy)
    transform.rotate(turn)
    transform.scale(size,size)
    paw = path("-48 -5 Q-54 12 -51 26 Q-43 48 -23 43 Q-8 55 15 44 Q33 49 44 38 "
               "Q65 39 64 20 Q66 -13 46 -24 Q35 -60 -9 -57 Q-43 -53 -48 -5")
    foot = sk.Path().addPath(paw,transform)
    return arm,foot,(x,y,length,angle),(x+dx,y+dy,size,turn)


def _coat(c,parts,paint,width):
    """Prime the pooled outer edge first. Adjacent washes erase interior joins."""
    for part in parts:
        mark(c,part,K,width)
    for part in parts:
        mark(c,part,paint)


def _toes(c,wrist,far):
    with place(c,*wrist):
        for j,(u,v,turn) in enumerate(((-40,13,17),(-15,17,6),(15,14,-4),(40,8,-15))):
            with place(c,u,v,.85 if j==0 else 1,turn):
                hair(c,(-9,20,-16,-12,3,-28,15,-14),K,5.8,1,221)
                hair(c,(0,-10,23,-28,8,2,17,15),W,12,2,28 if far else 60)
                mark(c,"-6 13 Q-5 8 7 6 Q21 7 17 22 L15 17 Q14 29 23 44 "
                     "Q1 37 -6 13")
                hair(c,(9,16,6,24,13,37,19,39),0x857E82,3,1,173)
        hair(c,(-42,-26,-21,-42,9,-18,29,-43),K,5,1,127)


def _muscle(c,leg,back,stretch,fall=0):
    """Let the light cross the shoulder root, then catch the lower joint."""
    arm,_,(x,y,length,angle),wrist=leg
    with place(c):
        c.clipPath(arm)
        with place(c,x,y,1,angle):
            bloom(c,-33,length*.72,100,K,34)
            h = length
            if back:
                hair(c,(-85,2,-86,.23*h,39,.33*h,-48,.67*h),W,26,2,88)
                hair(c,(78,-37,138,.14*h,71,.43*h,42,.49*h),K,19,2,140)
                hair(c,(-52,.61*h,-63,.69*h,-19,.87*h,-33,h),0x78747B,17,2,133)
            else:
                hair(c,(-65,-18,-131,.25*h,-37,.66*h,-37,.81*h),K,29,2,139)
                hair(c,(49,19,65,.52*h,1,.56*h,21,.93*h),W,24,1,41)
                hair(c,(-51,.18*h,-25,.33*h,44,.37*h,76,.19*h),K,14,2,84)
            # The gold line is carried by the muscle instead of the wrist.
            with place(c,21 if back else -14,3,.79-.31*stretch,-8,back):
                mark(c,"-86 13 C-39 62 31 -17 57 94 C88 179 -51 182 -39 122 "
                     "Q-23 77 11 107 Q-39 92 -30 142 C-4 178 61 139 44 96 "
                     "C28 14 -54 69 -86 13",BRASS,a=85 if fall else 194)
                hair(c,(-54,-27,-23,4,49,-17,55,36),BRASS,8,1,141)
    with place(c,x,y,1,angle):
        if back and stretch < .5:
            hair(c,(-35,-72,58,-105,121,-23,93,.23*length),K,11,2,192)
            hair(c,(-1,.34*length,-12,.22*length,-100,31,-62,-18),K,6,1,116)
        elif not back:
            hair(c,(-77,-6,-55,-35,-3,-38,18,10),K,10,2,139)
            hair(c,(39,-15,66,-6,90,27,81,.32*length),K,7,2,158)
            hair(c,(-63,-6,-66,-23,-57,-32,-42,-36),W,7,2,78)
    _toes(c,wrist,False)

def wisp(c,x,y,t,weight=1):
    """Follow the larger blue flame with two loose flicks."""
    bend=48*sin(t*8)
    with place(c,x,y,weight,28*sin(t*4)):
        hair(c,(0,0,-99,48,-107,194,-192+bend,76),FOAM,33,2,202)
        hair(c,(-155,107,-213,115,-178,-16,-249+bend,-43),FOAM,24,2,188)
        hair(c,(-55,58,-26,12,-17,17,33,-51),FOAM,11,2,159)
        bloom(c,-109,84,88,FOAM,72)


def _tail(c,x,y,t,stretch,fall):
    wave=sin(5*t)
    h=121*wave+267*fall+stretch*(128-117*wave)
    reach=328+196*stretch-203*fall
    with place(c,x-49,y-21):
        bend=-171+159*stretch
        end=-111-180*stretch
        hair(c,(0,0,-231,bend,end,h+95,-reach,h),K,33,2)
        hair(c,(0,0,-230,bend+9,end,h+84,-reach,h),0x77757B,21,2)
        hair(c,(-11,-6,-234,bend-7,end,h+108,-reach,h-2),K,4,2)
        with place(c,-reach,h,.86,20-54*fall-23*wave):
            shape(c,"4 0 C-13 -82 -76 -27 -131 -84 Q-118 -34 -67 -21 "
                  "Q-119 -21 -162 -52 C-126 47 -32 17 4 0Z",0x9FC8D0,4)
            hair(c,(-15,0,-93,65,-116,-23,-210,-31),K,6,1)


def front(c,t,roar):
    """The crest rises but both wrists stay on the same horizontal plane."""
    for i in (-1,1):
        with place(c,flip=i<0):
            with place(c,248,-59+27*roar):
                c.scale(1.3,1)
                leg=_leg(0,0,(27+23*roar,374-27*roar),False,0)
                paint=wash(20,21,19,366,0x373C40,SLATE,0x63676B,0x3F4045)
                _coat(c,leg[:2],paint,11)
                _muscle(c,leg,False,0)
                hair(c,(17,143,66,183,-61,266,1,282),BRASS,10,1,171)


def flank(c,t,hip,paws,stretch=0,fall=0,neck=(169,-72)):
    """One continuous wet silhouette for the neck, spine and near limbs."""
    hx,hy=hip
    near,far,hind,other=paws
    _tail(c,hx,hy,t,stretch,fall)
    for leg in (_leg(hx+86,hy+32,other,True,stretch), _leg(63,29,far,False,stretch)):
        x,y=leg[2][:2]
        paint=wash(x,y,x-12,y+300,0x373439,0x53565D,0x878389,0x54575D)
        if fall:
            paint=wash(x,y-21,x-27,y+247,SLATE,0xC3BFC3,0xF5F3F9,0xA5A2A7)
        _coat(c,leg[:2],paint,8)
        _toes(c,leg[-1],True)
    haunch=_leg(hx,hy,hind,True,stretch)
    shoulder=_leg(-51,16,near,False,stretch,33*fall)
    spine=_spine(hip,stretch)
    parts=[spine,_throat(neck),*haunch[:2],*shoulder[:2]]
    coat=wash(-37,-90,-117,254,0x2A3034,0x454D51,0x5B646A,0x6C6B72)
    if fall:
        coat=wash(-37,-132,-114,200,SLATE,0x575F65,0x75767D,0xCAC6C9)
    _coat(c,parts,coat,11)
    # Both pools of light pass across the shoulder and hip into the ribs.
    # Trace every member in the same direction for the nonzero winding rule.
    skin=sk.Path()
    for part in parts:
        skin.addPath(part,sk.Matrix())
    with place(c):
        c.clipPath(skin)
        bloom(c,hx+12,hy+34,164,0xB9BEC4,57 if not fall else 77)
        bloom(c,-46,13,148,0xB9BEC4,44 if not fall else 67)
        bloom(c,hx+74,hy+51,129,K,54)
    with place(c):
        c.clipPath(spine)
        hair(c,(-75,-104,hx*.25,-160,hx+138,hy-42,hx-13,hy-102),K,53,2,119)
        hair(c,(hx-26,hy+71,hx+104,hy+14,-208,161,-3,126),W,89,2,133 if fall else 78)
        hair(c,(-2,82,-159,61,-69,-41,hx+87,hy-66),BRASS,7,2,154)
    # A broken crest catches the edge of the light. It follows the spine
    # even when the back is nearly vertical on the ledge.
    with place(c,0,0,1,degrees(atan2(-hy,-hx))):
        length=hypot(hx,hy)
        for j in range(6):
            u=-length*(.14+.088*j)
            v=-132+4*j+38*stretch
            hair(c,(u,v+21,u-34,v-27,u-59,v+23,u-87-j*7,v-27+16*sin(6*t+j)),
                 K,11-j,2,179-j*11)
    _muscle(c,haunch,True,stretch,fall)
    if fall:
        # The folded paw passes over the rib cage. Reserve the outer digits
        # before painting the short inside contour and the claws.
        mark(c,shoulder[1],SLATE)
        with place(c,*shoulder[-1]):
            hair(c,(-46,24,-7,63,71,39,67,-21),K,9,2)
            hair(c,(-43,-8,-21,-42,-13,-27,-2,-48),K,8,2)
    _muscle(c,shoulder,False,stretch,fall)
    wisp(c,hx+106,hy-62,t,.7)
    wisp(c,-28,126,t+1,.91)
