"""The same grandmother from the gift line, seen in the reflection."""
from math import sin

from xcm.engine.brush import place, key
from .donors import BARE, EDGE, OAT, _woven, grandmother
from .strokes import K, W, hair, mark, oval, shape, wash

HAZE=0xE1DADB
COAL=0x353038


def _helper(c,n):
    shape(c,"870 239 Q889 191 953 233 Q996 266 1024 574 L829 573 Q847 478 884 388Z",
          wash(873,238,980,411,HAZE,W,0x625C64),3)
    mark(c,"915 360 Q955 405 956 558 L898 565 Q942 481 915 360",COAL,3)
    shape(c,"883 213 Q884 287 937 349 L950 231 L925 220 Q915 304 883 213",
          wash(875,231,942,245,COAL,EDGE,COAL),2)
    shape(c,"860 205 Q883 242 838 322 L876 355 Q908 271 894 210",W,2)
    shape(c,"877 214 L896 258 L918 211 L904 195Z",BARE,1.8)
    hair(c,(897,269,888,226,888,215,913,215),W,8,1)
    tilt=key(n,(2010,-11),(2031,-15),(2049,-12),(2071,-16))
    with place(c,877,201,1,tilt):
        with place(c,34,-46,1,4*sin(n*.23)):
            shape(c,"-7 -2 Q12 -51 27 -7 Q33 10 25 33 Q21 49 31 60 L8 64 Q-2 13 -7 -2",
                  wash(24,0,0,44,K,EDGE,K),2)
            hair(c,(17,-18,39,17,9,30,33,58),K,3,2)
        oval(c,8,-11,49,51,K)
        shape(c,"-35 -28 Q1 -50 32 -29 L30 -5 Q48 -17 37 5 L26 14 Q15 34 -7 38 "
              "Q-42 15 -35 -28",wash(-25,-33,2,19,HAZE,BARE,W),1.9)
        hair(c,(-34,-33,-33,-64,13,-76,33,-37),K,3,2)
        for i in range(8):
            x=-32+8*i
            y=-25-4*sin(.6*i)
            hair(c,(x+3,-50,x-4,-40,x-3,y,x+9,y),K,11,2)
            hair(c,(x+6,-52,x-2,-41,x+6,-34,x+4,-28),W,1.7,2,104)
        hair(c,(-29,-42,-57,-19,-18,15,-59,43),K,5,2)
        hair(c,(25,-45,41,19,15,20,32,53),K,6,1)
        hair(c,(35,-4,40,-6,36,0,31,5),COAL,1.6)
        blink=key(n,(2035,1),(2037,.05),(2039,1))
        for j in (-1,1):
            with place(c,-8+16*j,4,1,-9*j):
                hair(c,(-8,-12,-4,-16,1,-15,7,-13),COAL,1.9,1)
                c.scale(.82 if j<0 else 1,blink)
                shape(c,"-11 -1 Q-1 -6 11 -5 Q4 10 -11 -1",W,1.1,COAL)
                oval(c,-2,0,4.4,4.5,COAL)
                oval(c,0,-2,1.2,1.1,W)
            x=-8+16*j
            hair(c,(x-9,4,x-7,2,x,1,x+11,4-6*blink),K,2.8,2)
        mark(c,"-11 6 L-11 13 L-9 13 M-9 24 Q-3 26 2 21",COAL,1.4)


def _pail(c):
    shape(c,"625 427 Q660 493 723 477 L760 428Z",
          wash(630,425,751,446,W,EDGE,K),2)
    oval(c,694,431,68,12,HAZE)
    oval(c,694,431,68,12,COAL,245,2)
    shape(c,"691 443 Q689 376 715 380 Q749 378 753 441 L746 441 "
          "Q737 387 716 386 Q695 389 697 443Z",EDGE,2)
    hair(c,(640,441,680,454,716,448,752,439),COAL,3,2)
    mark(c,"721 452 L739 449 M718 458 L735 455",COAL,1.8)


def kindness(c,n):
    _helper(c,n)
    _pail(c)
    shape(c,"755 396 Q725 446 741 557 L889 554 Q902 433 862 391Z",W,3)
    hair(c,(855,407,895,450,877,497,854,565),K,13,2)
    hair(c,(793,426,775,442,785,478,803,487),EDGE,3)
    with place(c,780,296):
        _woven(c,"-65 110 Q-102 78 -39 20 Q-29 -4 27 13 C91 22 123 103 75 120 "
               "L-6 127 L-68 128")
        shape(c,"-34 31 L-9 71 L4 53 L-14 25",HAZE,2)
        shape(c,"-17 114 Q-19 75 25 25 L52 25 Q0 80 1 122",EDGE,2)
        shape(c,"-38 105 Q3 124 80 97 L77 112 Q15 143 -38 120Z",EDGE,2)
        with place(c,0,0,1.02,11+2*sin(.18*n),flip=True):
            grandmother(c)
        _woven(c,"-64 84 Q-98 110 -64 136 Q-33 151 -17 119 L-39 96 Q-65 118 -64 84")
        shape(c,"-51 129 Q-42 92 -16 104 L-10 118 Q-38 109 -42 140Z",EDGE,2)
        shape(c,"-37 119 Q-25 98 -9 115 Q1 127 -9 136 L-17 139 Q-36 139 -37 119Z",
              OAT,2)
        mark(c,"-26 123 Q-21 129 -25 136 M-19 121 Q-15 128 -19 137 M-12 120 L-11 132",K,1.7)
        shape(c,"45 122 Q22 126 18 148 Q22 166 44 157 L55 144Z",OAT,2)
        mark(c,"25 146 L25 156 M31 146 L31 158 M37 147 L38 158",K,1.5)
        _woven(c,"58 35 C126 60 116 136 64 150 L37 124 Q70 92 45 63")
        shape(c,"32 126 Q48 116 71 149 L60 155 Q47 132 26 137Z",EDGE,2)
        # The far knuckles turn around the arm. Shorten the lower fingers
        # where they meet the cloth and hide the thumb behind the sleeve.
        with place(c,48,81,1,6+3*sin(n*.15)):
            shape(c,"-9 -2 Q-18 -9 -10 -12 Q-12 -18 -4 -16 "
                  "C9 -14 17 -8 14 -1 Q16 9 10 13 Q8 20 1 18 "
                  "Q-8 16 -6 10 Q-13 5 -9 -2",wash(-9,-7,10,12,W,BARE,0xC6A59B),1.9)
            hair(c,(-11,-12,-7,-11,5,-11,10,-4),K,1.95,2)
            hair(c,(-10,-2,-5,-3,3,-2,10,3),COAL,1.66,1)
            hair(c,(-6,10,-4,7,2,8,8,11),COAL,1.4,1)
    # Near fingers cup the outside of the sleeve and follow the bend at the wrist.
    shape(c,"946 244 C1013 290 995 447 902 433 L885 374 Q939 355 943 277",
          wash(917,233,984,354,HAZE,W,W),2.7)
    hair(c,(958,250,992,291,975,376,953,399),EDGE,3,2)
    shape(c,"884 374 Q915 412 900 432 Q881 423 884 374",HAZE,1.6)
    shape(c,"886 375 Q868 376 861 389 Q859 394 866 391 L871 388 "
          "Q865 394 857 400 Q854 405 860 405 Q854 414 863 411 "
          "Q863 417 873 411 Q877 415 888 403 L897 389Z",
          wash(878,379,885,409,W,BARE,0xE3C2B7),1.7)
    hair(c,(860,405,866,399,872,398,877,391),COAL,1.4,2)
    hair(c,(863,411,869,407,876,403,883,395),COAL,1.4,2)
    hair(c,(872,411,876,408,882,406,886,400),COAL,1.2)
