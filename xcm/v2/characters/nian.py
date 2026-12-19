"""Nian in human and animal poses. Local origin at the bridge of the nose."""
from math import sin

from xcm.engine.brush import place
from .strokes import K, W, wash, mix, mark, hair
from .portrait import face
from .silk import lock
from . import lion, prowl, roar
from .gesture import costume, hands

INK = 0x302B34


def _locks(c, t, wind, glow, back=False, turn=0, prayer=False):
    """Each lock springs from a fixed root. Length delays both lift and recoil."""
    black = mix(0x07060B, 0xFFFADE, glow)
    shine = mix(0x5A535C, 0xFFC3D5, glow)
    light = wash(-35,-196,51,214,0xB6E5ED,0xFFEEB9,0xE0A5F3,0x90ECE2,0xFFB9CB)
    base = wash(0,-42,0,221,black,mix(0x39353B,0xADEAE9,glow),mix(0x968F96,W,glow))
    for side in (-1, 1):
        with place(c,flip=side<0):
            if back:
                mark(c,"-6 -72 C105 -184 181 -88 178 31 Q151 110 180 148 "
                     "Q251 248 185 414 L-6 470Z",base)
                strands = [
                    (132,-52,226,-27,107,78,193+20*side,136,68),
                    (134,-9,198,129,292,90,275,221,53),
                    (134,24,128,173,309,147,227,355,41),
                    (106,16,94,107,163,90,100,148,27),
                    (159,56,131,153,288,199,243,334,73),
                ]
            elif side < 0:
                strands = [
                    (2,-188,79,-261,113,-122,148,-205,42),
                    (26,-142,122,-192,176,-136,189,-79,66),
                    (106,-128,205,-125,163,-4,241,-79,77),
                    (122,-38,171,-15,218,16,228,-18,41),
                    (137,-8,200,-50,268,-2,237,93,71),
                    (129,10,217,-14,246,55,194,98,43),
                    (135,-23,174,-51,235,-34,255,43,17),
                ]
            else:
                strands = [
                    (0,-193,71,-247,103,-138,174,-206,49),
                    (34,-145,133,-255,218,-110,190,-66,63),
                    (87,-113,235,-153,166,-13,251,-70,101),
                    (117,-65,165,0,218,-70,256,1,58),
                    (147,-21,140,130,282,161,279,57,51),
                    (157,-6,163,53,244,16,236,83,27),
                    (157,12,157,71,224,176,279,85,12),
                ]
            if prayer:
                # The lifted wrists leave a crescent of paper behind each palm.
                # The far ends uncurl while the hands move in.
                reach=103*wind-5+5*sin(t*4+side)
                curl=16*sin(t*3.5+side)
                if back:
                    strands=[
                        (115,-43,142,34,211,44,175,102,47),
                        (115,1,131,89,235+reach,171,287+reach,78+curl,49),
                        (141,39,181,146,244+reach,86,280+reach,247+curl,37),
                        (106,16,94,107,163,90,100,148,27),
                        (147,32,149,170,247+reach,91,238+reach,284,57)]
                else:
                    strands[2:] = [
                        (96,-119,191,-138,157,-39,244+reach,-98+curl,77),
                        (111,-62,161,13,207,-89,246+reach,-1+curl,51),
                        (116,-11,192,-45,281+reach,-8,242+reach,76+curl,64),
                        (142,12,165,63,234+reach,-86,257+reach,51,24),
                        (151,13,188,-33,281+reach,-8,230+reach,88+curl,11)]
            if wind and not back and not prayer:
                drift = side*turn*wind
                hair(c,(74,-88,225-64*drift,124,311-214*drift,-203,
                        397-283*drift,51+153*max(0,drift)),base,176,2,wind*184)
            for j,(x,y,u,v,h,k,m,n,width) in enumerate(strands):
                length = .3+.7*min(1,abs(n-y)/160+j*.07)
                wave = sin(4*t-length*2+side+j*.76)
                flutter = sin(5*t-3*length+side*j)
                # At full lift each tip curls in a different direction.
                lift = wind*(.92+.08*wave)
                if prayer:
                    lift *= .15
                if back:
                    fan = ((204,108,293,-12,351,69),
                           (209,169,369,15,412,193),
                           (240,180,344,63,377,253),
                           (156,148,258,82,301,174),
                           (157,179,401,75,366,314))
                else:
                    fan = ((78,-271,113,-119,192,-230),
                           (171,-258,159,-49,302,-163),
                           (191,26,331,-261,398,-38),
                           (186,97,371,-150,437,49),
                           (320,182,377,-82,340,147),
                           (166,110,285,102,305,61),
                           (263,135,415,-118,399,-9))
                a,b,d,e,f,g = fan[j]
                trail = turn*wind
                u += (a-u)*lift - side*64*trail
                v += (b-v)*lift
                h += (d-h)*lift - side*214*trail
                k += (e-k)*lift+13*wave+47*lift*sin(2*j+side)
                m += (f-m)*lift - side*283*trail + 12*wave
                n += (g-n)*lift+13*flutter+59*lift*sin(j+side)
                if trail*side>0:
                    n += 153*trail
                if back:
                    hair(c,(x,y,u+2,v+22,h,k+26,m,n+28),base,width*1.35,1,123)
                if glow>.6:
                    hair(c,(x,y,u,v,h,k,m,n),light,width,2)
                    hair(c,(x,y-6,u-2,v-16,h,k-11,m,n),shine,width*(.34+.29*wind),2,130+59*wind)
                    hair(c,(x,y-3,u-8,v-13,h+4,k-22,m+6,n-17),W,3,2,161)
                else:
                    lock(c,(x,y,u,v,h,k,m,n),width,4.3*j+side+wave*.35,
                         .47+.22*wind,ink=black)
                hair(c,(x,y,u+7,v+12,h+12,k+9,m+4,n+4),black,width*.47,2,197)
                if wind and j in (1,3,4):
                    hair(c,(x,y,u,v+21,h+32,k-27,m,n-25),shine,width*.54,2,wind*159)
                if j in (0,2,4):
                    hair(c,(x,y,u,v+width*.51,h+18,k+14,m+4,n+13),black,9,2,178)
                    hair(c,(x,y,u-8,v-width*.49,h+10,k-8,m+3,n-9),shine,6,1,140)
                    for i in range(4):
                        a = i*4-10
                        hair(c,(x,y+a,u+a,v+width*.58,h+a,k+16+a,m+a,n+2*a),
                             black,1.1+i*.36,1,160)
    if not back:
        hair(c,(0,-192,-1,-242,-54,-262,-85+14*sin(t*3),-234),black,10,2)


FIRE = 0x98EEEE


def beast(c,x,y,s=1,*,t=0,tilt=0,side=0,openjaw=0,full=True,lift=0,
          upward=False,quarter=False):
    """Keep the bridge of the nose as the pivot through all four views."""
    with place(c,x,y,s):
        if full:
            prowl.front(c,t,openjaw)
        with place(c,0,0,1,tilt):
            if upward:
                roar.lifted(c,t,side,openjaw,lift)
            elif quarter:
                roar.quarter(c,t,openjaw)
            elif abs(side) >= .9:
                with place(c,flip=side<0):
                    lion.profile(c,t,openjaw,lift)
            else:
                lion.frontal(c,t,side,openjaw,lift)


def girl(c,x,y,s=1,*,t=0,blink=0,gaze=0,tilt=0,glow=0,
         smile=0,look=0,wind=0,fierce=0,mouth=0,scars=False,yaw=0,
         pitch=0,brow=0,focus=0,shade=0,reach=None,nod=0,prayer=False,launch=0):
    """Translate the torso once. Pivot the head and hair together above the neck."""
    with place(c,x,y,s):
        with place(c,0,nod,1,tilt):
            _locks(c,t,wind,glow,True,yaw,prayer)
        if reach:
            # The shoulder advances into the dive before the face follows it.
            with place(c,-21*launch,-93*launch,1,16*launch):
                costume(c,reach,shade)
        with place(c,0,nod,1,tilt):
            _locks(c,t,wind,glow,turn=yaw,prayer=prayer)
            face(c,t,blink=blink,gaze=gaze,look=look,glow=glow,scars=scars,
                 smile=smile,fierce=fierce,mouth=mouth,wind=wind,yaw=yaw,pitch=pitch,
                 brow=brow,focus=focus,shade=shade)
        if reach:
            hands(c,reach,shade)
