"""U07 and U10. The same neighbours give food, whisper and celebrate."""
from functools import lru_cache
from math import sin, cos
from random import Random

from xcm.engine import canvas
from xcm.engine.brush import (INK, MILK, box, dot, draw as pen, glow, key,
                              line, place, twig, wash, ease)
from xcm.v2.characters.donors import donors
from xcm.v2.characters.figure import waking, courtyard, procession
from xcm.v2.characters.bearer import bearer
from xcm.v2.characters.sweets import children, child as _child
from xcm.v2.characters.strokes import hair

PINK, RED = 0xE5677A, 0xC82D2B
STONE, CHAR = 0xAEA7A8, 0x423E44


def _peach(c,x,y,s,seed):
    r=Random(seed)
    with place(c,x,y,s):
        twig(c,[(0,14),(-12,-58),(32,-118),(24,-168)],14,CHAR,32)
        for j in range(9):
            xx,yy=r.uniform(-103,123),r.uniform(-165,-71)
            twig(c,[(6,-76),(xx*.54,yy+22),(xx,yy)],4,CHAR,j)
            glow(c,xx,yy,62,PINK,85)
            for _ in range(16):
                dot(c,xx+r.gauss(0,22),yy+r.gauss(0,14),r.uniform(3,13),6,PINK,r.randrange(36,131))


def _wall(c,r):
    # Broad plaster washes followed by small stones peeking through the lime.
    # Follow the window light across the upper left of each broken edge.
    for x,y in ((26,200),(250,362),(553,203),(658,258),(1142,281)):
        glow(c,x,y,184,0x827B80,46)
        for _ in range(17):
            u,v = r.gauss(x,77),r.gauss(y,64)
            with place(c,u,v,r.uniform(.43,1.49),r.uniform(-28,19)):
                d = r.uniform(7,24)
                stone = wash((-8,-17),(3,19),0x746B70,0x9B9290,0xD3CDD0)
                pen(c,f"-26 3/-22 -23 5 {-d}/34 -19 28 3/15 {d} -26 3",stone,a=r.uniform(16,62))
                hair(c,(-21,-5,-11,-16,0,-d,11,-d+3),MILK,5,2,76)
    for _ in range(470):
        x,y=r.uniform(0,1470),r.uniform(-80,560)
        hair(c,(x,y,x+3,y+19,x-4,y+58,x+2,y+r.uniform(62,170)),
             r.choice((MILK,INK)),r.uniform(.6,7),1,r.uniform(5,19))


def _room(c,r):
    box(c,0,0,1440,640,wash((0,0),(1361,36),0xCBC5C4,0xE7E1E2,0xB4ADB1))
    _wall(c,r)
    box(c,336,-15,224,300,CHAR,64)
    box(c,347,0,193,267,wash((411,12),(453,285),0xFFFAE8,MILK))
    for i in range(12):
        x = 338+r.uniform(-7,3)
        hair(c,(x,1,x+6,110,x-7,227,x+4,300),CHAR,r.uniform(1,6),2,38)
        y = 274+r.uniform(-9,15)
        hair(c,(333,y,387,y+7,485,y-7,561,y-9),0xA29798,r.uniform(5,12),2,85)
    glow(c,433,169,267,MILK,170)
    for j in range(10):
        y = 11*j + 12
        twig(c,[(332,y),(445,y+1),(566,y-7)],16,CHAR,j,187,13)
        hair(c,(338,y-4,387,y-6,476,y+3,536,y-8),MILK,3,2,110)
        hair(c,(536,y-6,511,y+1,401,y-2,377,y+3),CHAR,9,2,108)
    for x in (368,508):
        line(c,x,0,x,187,1.7,CHAR)
        dot(c,x,186,3,7,CHAR)
    for i in range(2):
        x,y=108+66*i,134+115*i
        with place(c,x,y,1-.36*i,-31+92*i):
            dot(c,0,0,98,66,wash((-64,0),(95,5),0x938888,0xBFB1A7))
            dot(c,0,0,98,66,CHAR,137,3)
            for j in range(12):
                u = r.uniform(-59,62)
                h = r.uniform(-47,47)
                hair(c,(u-21,h*.55,u-12,h,u+22,h*1.4,u+29,h*.49),
                     INK,r.uniform(1.4,7),2,r.uniform(78,173))
            hair(c,(-76,42,-115,-11,-56,-57,15,-62),CHAR,7,2,158)
            hair(c,(82,-34,58,-60,22,-46,15,-49),MILK,4,2,72)
    line(c,52,106,69,0,4,CHAR)
    line(c,169,80,69,0,4,CHAR)
    box(c,974,0,58,557,wash((971,0),(1039,0),0x51484A,0x6C6368,0x464047),165)
    for j in range(16):
        x = r.uniform(969,1044)
        hair(c,(x,-10,x+6,165,x-8,327,x+2,562),CHAR if j%3 else MILK,r.uniform(1,6),2,47)
    for x,y,s in ((-232,397,.9),(385,393,1.3)):
        with place(c,x,y,s):
            for side in (21,368):
                twig(c,[(side,43),(side+3,262),(side-8,319)],29,CHAR,19)
            pen(c,"0 20/378 0/426 28/41 58/0 20",0x958882,2)
            pen(c,"40 57/426 28/426 51/40 85",CHAR,a=165)
            hair(c,(43,58,111,58,299,36,427,29),INK,5,2,206)
            for i in range(26):
                xx=r.uniform(47,260)
                line(c,xx,47-xx*.057,xx+83,40-xx*.057,2,INK,r.uniform(12,61))
            for i in range(10):
                y = 60+i*2.3
                hair(c,(44,y,131,y-7,251,y-21,401,y-26),MILK if i%4 else CHAR,
                     2+i%3,2,27)
            for i in range(3):
                dot(c,154+i*28,11-i*4,21,16,wash((154,3),(159,22),0xA09A90,0x362D30))
                line(c,154+i*28,1-i*4,146+i*28,-17,2)
    with place(c,38,8):
        pen(c,"2 393/-18 371 -5 345 6 338/19 320/17 305/47 304/47 337/71 384 51 396/2 393",
            wash((3,355),(62,342),0xE4E1DD,MILK,0xBFB5B3),3)
        hair(c,(39,312,27,328,13,357,18,380),STONE,12,2,118)
        hair(c,(16,304,31,313,50,302,55,307),INK,9,2)
        pen(c,"73 385/78 410 103 411/119 408 121 384",MILK,2)
        dot(c,97,384,24,6,CHAR,179)
        hair(c,(74,382,87,388,108,387,122,383),INK,4,2)
    pen(c,"1100 540/1104 474 1193 461 1382 514/1440 640/1000 638",MILK,4,168)


def _courtyard(c,r):
    box(c,0,0,1440,640,wash((23,0),(861,52),0xEEE8E8,0xFFFEFC,0xEEE9E9,MILK))
    for j in range(195):
        x,y=r.uniform(-10,1440),r.uniform(180,600)
        a=r.uniform(12,39)
        twig(c,[(x,y),(x+r.uniform(21,64),y+r.uniform(-7,4))],
             r.uniform(5,36),STONE,j,a,1)
    box(c,219,160,166,424,wash((320,130),(211,574),0x6C6162,0x716466,0x948887),225)
    for i in range(24):
        x=r.uniform(218,382)
        line(c,x,165,x+2,567,r.uniform(.6,6),CHAR,r.uniform(6,30))
    for j in range(9):
        y=167+j*16
        twig(c,[(214,y),(308,y+3),(392,y-5)],11,MILK,j,r.randint(86,174))
        hair(c,(381,y-4,334,y+1,297,y-7,210,y+1),MILK,5,2,83)
    for x in (210,391):
        twig(c,[(x,133),(x,287),(x+5,575)],21,0x726969,x,137)
        glow(c,x,510,78,RED,126)
    box(c,757,197,118,132,STONE,54)
    for j in range(3):
        box(c,764+36*j,199,24,78,MILK,206)
    for x in range(-50,660,4):
        width=r.uniform(7,27)
        s = x+r.gauss(0,15)
        twig(c,[(s-19,0),(x,89),(s+9,r.uniform(156,221))],width,0x8E8587,x,46,5)
        hair(c,(x,19,s+4,92,s,151,s-9,r.uniform(181,236)),INK if x%8 else MILK,
             r.uniform(1.5,6),2,41)
    glow(c,542,146,127,MILK,159)
    for j in range(12):
        for side in (1,-1):
            twig(c,[(480,193+j*14),(480+side*20,219+j*14)],11,RED,j,91,2)
    for j in range(36):
        x = r.uniform(0,1390)
        with place(c,x,529,r.uniform(.62,1.46),r.uniform(-13,16)):
            pen(c,"-41 33/-48 -24 -33 -38/-21 -51 12 -58 29 -31/43 -3 46 35",
                wash((0,-60),(0,29),0x9B9394,0xE6E2DF),a=r.randint(81,126))
            hair(c,(17,-42,38,-28,43,-13,44,35),MILK,6,2,139)
    for x in (73,122):
        twig(c,[(x,373),(x-16,510),(x-23,636)],21,CHAR,40)
        hair(c,(x,373,x-9,413,x-11,492,x-12,526),INK,13,2,145)
    twig(c,[(53,378),(95,381),(145,379)],20,CHAR,52)
    for y in (490,508):
        twig(c,[(25,y),(64,y),(128,y-3)],27,CHAR,y,155)
    trunk = wash((1192,424),(1290,242),0x716568,0x3F373C,0x60545A)
    pen(c,"1004 635/1034 490 1240 468 1241 318/1246 206 1210 126 1119 76/"
        "1205 88 1296 196 1304 300/1323 434 1196 491 1126 638",trunk,a=223)
    hair(c,(1118,84,1188,75,1271,189,1286,265),CHAR,47,2)
    hair(c,(1242,254,1210,102,1043,51,929,-92),CHAR,51,2)
    hair(c,(1248,247,1206,133,1072,119,888,-31),CHAR,25,2)
    twig(c,[(1247,223),(1176,152),(1088,157),(1044,121),(1033,67)],28,CHAR,74)
    hair(c,(1279,294,1249,189,1118,129,1095,-10),CHAR,27,2)
    hair(c,(1100,157,1014,113,975,139,853,52),CHAR,17,2)
    for i in range(38):
        v = r.uniform(-27,25)
        x = 1043+r.uniform(-32,23)
        hair(c,(x,602,1157+v,443,1284+v,491,1269+v,213),
             MILK if i%4==0 else CHAR,r.uniform(1,9),2,r.randint(38,124))
    for i in range(47):
        v=i/46
        x = 1278-207*v*v+r.uniform(-34,36)
        y = 270+318*v
        hair(c,(x,y,x+r.uniform(-19,9),y+6,x-36*v,y+22,x-61*v,y+52),
             MILK if i%4==0 else CHAR,r.uniform(3,18),2,r.randint(53,155))
    twig(c,[(1164,163),(1109,109),(987,115),(930,58)],20,CHAR,33)
    for i in range(18):
        x=r.randint(807,1330)
        y=53+int((x-879)*.22)+r.randint(-69,66)
        bend=sin(2.26*i)
        twig(c,[(x+111,y+32),(x+11,y+25*bend),(x-59,y-37+33*bend)],r.uniform(4,17),CHAR,80+i)
        glow(c,x,y,49,PINK,83)
        for _ in range(7):
            a=x+r.gauss(0,47)
            b=y+r.gauss(0,23)
            for j in range(5):
                angle = 1.257*j+i*1.74
                dot(c,a+7*cos(angle),b+7*sin(angle),r.uniform(4,9),r.uniform(4,9),
                    PINK if j%3 else 0xEE9FAC,r.randint(64,170))
            dot(c,a,b,2.8,3,0xB43E50,158)
            dot(c,a-1,b-3,1.7,2,MILK,171)
            glow(c,a-3,b,21,PINK,83)


def _street(c,r):
    box(c,0,0,1440,640,wash((0,-36),(0,485),0xF4F0F1,MILK,MILK))
    for side in (1,-1):
        with place(c,704,451,1,0,side<0):
            for j in range(6):
                x=r.uniform(123,460)
                y=r.uniform(-204,-80)
                twig(c,[(x-54,y+92),(x,y),(x+65,y-21)],8,CHAR,j,79)
                for i in range(33):
                    glow(c,r.gauss(x,44),r.gauss(y,23),r.uniform(17,56),
                         0x766971 if i%7 else PINK,r.uniform(22,54))
                hair(c,(x-49,y+90,x+12,y+22,x-12,y-4,x+54,y-34),CHAR,7,2,93)
                hair(c,(x-4,y+27,x-11,y-8,x-46,y-7,x-62,y-39),CHAR,4,2,146)
            for j in range(3):
                x=187+j*136
                z=(.31,.69,1.55)[j]*(1 if side<0 else .68)
                with place(c,x,0,z):
                    pen(c,"-94 177/-94 -52/7 -147/214 -270/220 175",
                        wash((0,-174),(22,164),0xE4DAD0,0xF5EDE8,MILK),1,238,STONE)
                    pen(c,"-115 -48/5 -166/201 -303/246 -264/-5 -118/-115 -48",
                        wash((74,-180),(86,-157),0x877E7B,0xD7CCC6),a=173)
                    for k in range(14):
                        d = r.uniform(-12,19)
                        hair(c,(-115,-48+d,18,-160+d,118,-245+d,204,-305+d),
                             CHAR if k%4 else MILK,r.uniform(2,15),2,r.randint(13,83))
                    for i in range(61):
                        h=r.uniform(-76,108)
                        line(c,h-19,-109-h*.79,h+11,-73-h*.79,2,CHAR,r.uniform(12,66))
                    for dx in (22,52,82,112,142):
                        hair(c,(dx,-99-dx*.7,dx-2,-78-dx*.7,dx+4,-23-dx*.5,dx,36-dx*.51),
                             CHAR,10,2,156)
                    hair(c,(16,-52,52,-74,109,-118,147,-142),CHAR,6,1,160)
                    for k in range(3):
                        with place(c,2,-100+41*k,1,-14+r.uniform(-8,8)):
                            dot(c,0,0,19,18,RED,164)
                            hair(c,(-21,1,-18,-26,14,-20,17,-6),RED,6,2,173)
                            hair(c,(16,-9,25,8,4,19,-11,14),0xC24543,5,2,119)
                            for i in range(5):
                                line(c,-11+i*5,8,-19+i*5,15,1.4,MILK,94)
                    for i in range(6):
                        twig(c,[(-25+i*4,146),(-34+i*4,36),(-34+i*4,-65)],
                             8,STONE,i,131,3)
            for j in range(4):
                x=r.uniform(461,678)
                y=r.uniform(-420,-323)
                twig(c,[(738,-493),(x,y),(x-111,y+36)],7,CHAR,33+j,152)
                for k in range(8):
                    a=x-16*k
                    b=y+4*k
                    h = r.uniform(-38,75)
                    hair(c,(a,b,a-13,b+h*.28,a-21,b+h*.73,a-33,b+h),
                         CHAR,r.uniform(7,17),2,179 if side<0 else 89)
    for j in range(4):
        x = 1231+45*j
        twig(c,[(x,614),(x-5,471),(x+5,343+6*j)],22,CHAR,j,206)
    for j in (375,429):
        hair(c,(1428,j-13,1365,j-18,1236,j,1193,j+29),CHAR,18,2,194)
    glow(c,633,409,299,MILK,218)


def _valley(c,r):
    box(c,0,0,1440,640,wash((0,0),(0,585),0xFBF4ED,MILK,0xFDFDFD))
    for i in range(18):
        x=r.uniform(-64,1410)
        height=165+abs(x-639)*.29+r.uniform(-97,22)
        for j in range(15):
            dx=r.uniform(67,208)
            h=height*r.uniform(.83,1.05)
            pen(c,f"{x-dx} 407/{x-58} {512-h} {x-82} {458-h} {x} {455-h}/"
                f"{x+41} {440-h} {x+dx*.42} {548-h} {x+dx} 410",
                wash((x,431-h),(x,413),0x665E63,MILK),a=r.uniform(6,23))
            hair(c,(x-33,455-h,x-78,483-h,x-42,532-h,x+48,409),
                 STONE if j%3 else MILK,34+j*2,2,12)
    # Pale cuts in the lower wash separate field from field.
    for i in range(18):
        x,y = 45+i*74,399+i%5*34
        hair(c,(x-128,y+14,x-37,y+33,x+66,y-43,x+161,y-30),STONE,11+i%7,2,156)
        hair(c,(x-138,y+17,x-27,y+33,x+56,y-41,x+181,y-25),MILK,9+i%7,2,156)
    for i in range(24):
        x,y=r.uniform(0,1389),r.uniform(421,594)
        s=r.uniform(.22,.48)
        twig(c,[(x-160,y+8),(x,y),(x+282,y+3)],16,STONE,i,151)
        _peach(c,x+104,y,s,i)
        with place(c,x,y,s):
            box(c,-55,-36,110,39,MILK)
            pen(c,"-94 -33/-4 -68/84 -29/0 -22",CHAR)
            box(c,-26,-21,11,16,STONE)
            box(c,27,-21,17,21,STONE)
    box(c,0,0,1440,640,MILK,74)


@lru_cache(maxsize=2)
def _backdrop(which):
    surface=canvas.Surface(2880,1280)
    brush=surface.getCanvas()
    brush.scale(2,2)
    (_room,_courtyard,_street,_valley)[which](brush,Random(498+which))
    return surface.makeImageSnapshot()


def _scene(c,which,x,y,s):
    c.drawImageRect(_backdrop(which),canvas.Rect.MakeXYWH(x,y,1440*s,640*s))


def _plum_tree(c,n):
    s=key(n,(1719,1.045),(1822,.932))
    _scene(c,1,min(0,640-641*s),-8,s)
    glow(c,640,340,337,MILK,83)
    glow(c,424 if n<1788 else 278,422,161,MILK,133)
    courtyard(c,n)
    children(c,n,_child)
    for i in range(22):
        dx=(n-1719)*1.7
        dot(c,723+571*sin(i*3.7)-dx,(i*91+dx*(1+i%3))%605,4,2,PINK,117)


def _market(c,n):
    _scene(c,2,-69+29*cos(n/15),-15,1.02)
    procession(c,n)
    bearer(c,n)


def _line(c,n):
    _scene(c,3,-69+29*cos(n/15),-15,1.02)
    procession(c,n)
    donors(c,n)
    if n>=2006:
        box(c,0,0,1280,540,MILK,185*ease((n-2006)/4))


def _dissolve(c,draw,n,start,end):
    # Merge the silhouettes with their own scenery on the two short overlaps.
    factor=c.image.width()/1280
    incoming=canvas.Surface(c.image.width(),c.image.height())
    layer=incoming.getCanvas()
    layer.scale(factor,factor)
    draw(layer,n)
    c.drawImageRect(incoming.makeImageSnapshot(),canvas.Rect.MakeWH(1280,540),
                    ink=canvas.Paint(Alphaf=ease((n-start)/(end-start))))


def _gifts(c,n):
    if n<1719:
        pan=key(n,(1598,0),(1654,39),(1719,7))
        s=key(n,(1598,1.08),(1656,1.04),(1718,.76))
        _scene(c,0,640-620*s+pan,257-266*s,s)
        waking(c,n)
        if n>=1664:
            u=ease((n-1664)/54)
            with place(c,640,281,2.42-u*1.67):
                for j in range(-6,7):
                    twig(c,[(153*j,-427),(154*j,-11),(153*j,430)],28,CHAR,j,207*ease((n-1664)/18),4)
                for j in (-1,1):
                    twig(c,[(-940,j*192),(-135,j*195),(1083,j*184)],37,CHAR,j,218*ease((n-1673)/12))
        if n>=1710:
            box(c,0,0,1280,540,MILK,231*ease((n-1710)/9))
        return
    if n<1822:
        _plum_tree(c,n)
        if n>1813:
            _dissolve(c,_market,n,1813,1822)
    elif n<1889:
        _market(c,n)
        if n>1880:
            _dissolve(c,_line,n,1880,1889)
    else:
        _line(c,n)


def draw(c,n):
    if n<2010:
        _gifts(c,n)
    else:
        from xcm.v2.characters.reunion import reunion
        reunion(c,n)
