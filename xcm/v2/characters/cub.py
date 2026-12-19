"""The small, startled Nian between the two coils of firecrackers."""
from math import sin

from xcm.engine.brush import key, place
from .strokes import K, RED, W, hair, mark, shape, wash, oval
from .lion import mane, _horn, AMBER


def _limb(c, x, y, angle, scale, fur):
    with place(c,x,y,scale,angle):
        shape(c,"-45 9 C-51 105 -46 152 18 182 L101 194 Q152 159 107 138 "
              "Q46 142 52 25 Q27 -54 -45 9Z",fur,7)
        for j in range(3):
            with place(c,78+21*j,159+6*j):
                shape(c,"-11 -10 Q19 -22 14 20 Q13 32 -11 26",fur,6)
                mark(c,"-1 -6 Q18 -8 14 9 Q7 1 -1 -6")


def alarm(c,n):
    """The ears perk up first. The shoulders follow as the far eye disappears."""
    x=key(n,(2798,551),(2805,637),(2816,616),(2828,634),(2857,661))
    y=key(n,(2798,489),(2804,224),(2817,279),(2822,307),(2829,215),(2857,248))
    yaw=key(n,(2804,0),(2807,.43),(2811,1),(2822,.94),(2828,-.66),(2837,.45),(2856,.14))
    size=key(n,(2799,.162),(2806,.202),(2818,.194),(2828,.144),(2862,.061))
    cycle=(n-2804)*.59
    fur=wash(-98,77,98,298,0x50505A,0x969699,0xBAB6B7)
    with place(c,x,y+abs(sin(cycle))*11,size,4*sin(cycle),yaw<0):
        q=abs(yaw)
        tip=394+127*sin(cycle*.58)
        hair(c,(-43,318,-425,309,-66,601,tip,388),K,17,2)
        hair(c,(tip,389,tip+97,332,tip+131,388,tip+81,442),0xA9DFE3,48,1)
        _limb(c,64,372,2+27*sin(cycle),1.13,fur)
        _limb(c,73,194,-48+14*sin(cycle+1),1,fur)
        shape(c,"-101 139 Q-102 222 -154 338 Q-177 481 -11 453 Q193 448 102 333 "
              "Q69 280 111 166Z",fur,9)
        _limb(c,-111,381,31-27*sin(cycle),1.09,fur)
        _limb(c,-146,204,-24-33*q-13*sin(cycle+1),1,fur)
        with place(c,61*q,-8*sin(cycle),.84,-9*q):
            mane(c,n/30,q)
            shape(c,"-182 8 Q-150 -193 38 -143 Q253 -148 211 46 "
                  "Q176 183 14 145 Q-169 188 -182 8Z",fur,6)
            for side in (-1,1):
                with place(c,41*q,0,.78,flip=side<0):
                    _horn(c)
            with place(c,132*q,0):
                mark(c,"0 -182 L-13 -97 L0 -77 L14 -94Z",RED)
                for i in (-1,1):
                    if i==1 and q>.82:
                        continue
                    with place(c,76*i*(1-.58*i*q),-8,1-.49*q*i,flip=i<0):
                        oval(c,0,0,51,47,AMBER)
                        oval(c,0,0,51,47,K,w=9)
                        oval(c,9*i*q,4,9,13,K)
                        mark(c,"-42 -40 C-102 -72 18 -122 57 -80 Q89 -77 97 -122 "
                             "Q117 -66 74 -54 Q17 -86 -42 -40")
                        mark(c,"17 47 Q69 16 63 -18 Q84 38 17 47",RED)
                shape(c,"-89 78 Q0 85 81 61 Q124 201 -11 187 Q-82 192 -89 78Z",0xAFD8E1,8)
                mark(c,"-57 64 Q-54 18 2 36 Q66 17 69 62 Q7 112 -57 64")
                oval(c,31,47,13,5,W)
                mark(c,"-78 85 L-58 118 L-48 87 M47 85 L69 112 L75 79",W)
