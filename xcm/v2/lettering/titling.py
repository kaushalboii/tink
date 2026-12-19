"""U13 title hand. The four impressions have individual brush loading.

Draw in field coordinates on a temporary, supersampled slip. A loaded stroke
has a cut silhouette. On the lift, the tuft opens and only some bristles
still mark the paper. Both gestures live in the same coordinate system.
"""
from functools import lru_cache
from math import hypot
from random import Random

import cv2 as cv
import numpy as np

from xcm.engine import canvas as sk
from xcm.engine.brush import path


def _lay(c, gesture, density=1):
    c.drawPath(path(gesture), sk.Paint(Color=sk.ColorWHITE, Alphaf=density))


def _split(c, rng, *knots, count=51, cut=False):
    """Comb a cubic through a turning stroke, adding hairs or exposing paper.

    Each knot carries its own span. Vary the point where each hair loses
    contact. Normal offsets follow the centreline even as it doubles back.
    """
    colour = sk.ColorBLACK if cut else sk.ColorWHITE
    rails = []
    for i in range(0,len(knots)-1,3):
        a,b,d,e = knots[i:i+4]
        for j in range(25):
            t = j/25
            u = 1-t
            x,y,r = (u**3*a[k]+3*u*u*t*b[k]+3*u*t*t*d[k]+t**3*e[k] for k in range(3))
            dx,dy = (u*u*(b[k]-a[k])+2*u*t*(d[k]-b[k])+t*t*(e[k]-d[k]) for k in range(2))
            length = max(.1,hypot(dx,dy))
            rails.append((x,y,-dy/length,dx/length,r*.5))
    for _ in range(count):
        offset = rng.uniform(-1,1)
        pitch = rng.uniform(-.14,.14)
        size = rng.uniform(.22,1.42) * (1.28-.7*abs(offset))
        if cut:
            size *= .84
        end = int(len(rails)*rng.uniform(.42,1.04))
        start = int(rng.uniform(0,end*.34))
        tip = sk.Path()
        edges = [],[]
        for j,(x,y,nx,ny,radius) in enumerate(rails[start:end]):
            q = j/(end-start)
            shift = (offset+pitch*q)*radius + rng.uniform(-.16,.16)
            breadth = size*(1-.98*q**3)
            for edge,k in zip(edges,(shift-breadth,shift+breadth)):
                edge.append((x+nx*k,y+ny*k))
        tip.addPoly(edges[0]+edges[1][::-1], True)
        c.drawPath(tip, sk.Paint(Color=colour,Alphaf=rng.uniform(.39,.96)))


def _downbeat(c, rng):
    # A bent tip gathers weight on the right and rolls over on the left.
    _lay(c, "364 100 / 369 86 / 384 84 / 392 81 / 416 93 423 106 / 426 119 / 423 123 405 134 "
         "/ 391 141 365 188 354 192 / 346 193 331 185 / 311 181 / 315 173 "
         "/ 318 168 / 314 166 / 340 138 373 112 / 360 114 / 368 105")
    _split(c,rng,(401,113,35),(375,124,24),(331,177,63),(325,181,51),count=64)
    _split(c,rng,(328,149,16),(342,138,9),(365,119,6),(378,107,4),count=8,cut=True)
    _lay(c, "381 132 / 404 143 427 138 451 133 / 465 130 475 141 473 154 "
         "/ 477 163 459 163 / 427 158 405 170 393 159 / 383 152")
    _split(c,rng,(407,157,5),(428,153,3),(463,167,7),(471,166,1),count=12)
    # Pull the second crossbar into the short upright. Leave light in the box.
    _lay(c, "372 185 / 401 178 429 164 451 167 / 461 175 455 181 / 461 186 "
         "/ 433 180 399 195 / 386 201 / 378 193")
    _lay(c, "363 186 / 380 180 392 187 / 391 205 395 217 / 368 226 / 369 201")
    _lay(c, "284 246 / 295 240 / 294 236 / 301 232 / 318 235 391 213 450 203 "
         "/ 466 205 482 201 495 206 / 487 209 / 490 215 / 474 222 453 222 "
         "/ 410 226 335 249 308 266 / 290 280 / 280 275 / 282 265 / 278 257 / 286 254")
    _split(c,rng,(337,235,18),(389,213,25),(466,219,18),(488,214,17),count=66)
    _split(c,rng,(430,199,19),(455,204,16),(466,211,20),(491,214,3),count=27)
    _split(c,rng,(319,241,13),(347,227,8),(360,225,10),(391,213,2),count=9,cut=True)
    _split(c,rng,(456,224,15),(467,215,17),(489,215,18),(499,209,24),count=19,cut=True)
    # Compression, heavy stem, then a broken drag down the left of the credit.
    _lay(c, "400 152 / 418 147 / 439 155 / 431 171 433 178 / 429 197 434 235 425 286 "
         "/ 421 271 / 419 291 / 407 258 / 403 274 / 400 238 408 179 / 405 163")
    _split(c,rng,(418,193,27),(414,252,41),(419,300,34),(412,357,18),count=84)
    _split(c,rng,(411,256,27),(416,280,24),(415,321,27),(413,340,21),count=29,cut=True)
    _split(c,rng,(429,251,7),(427,284,11),(426,312,4),(422,329,4),count=11)
    _split(c,rng,(403,202,2),(405,221,2),(407,234,1),(408,239,2),count=5,cut=True)


def _echo(c, rng):
    _lay(c, "504 144 / 525 138 539 153 538 159 / 525 177 499 196 / 480 203 "
         "/ 505 174 509 156 / 506 150")
    _split(c,rng,(520,168,21),(506,188,24),(499,196,14),(488,201,22),count=28)
    _lay(c, "523 173 / 542 176 559 161 570 162 / 584 165 581 178 / 584 184 "
         "/ 573 190 548 184 530 191 / 521 181")
    _lay(c, "513 204 / 531 197 562 189 571 193 / 577 197 573 202 / 535 205 514 218")
    _lay(c, "512 205 / 525 198 528 207 / 532 223 533 230 / 517 235 / 515 214")
    _lay(c, "486 237 / 527 231 559 213 602 221 / 598 233 / 594 238 "
         "/ 556 233 518 245 492 256 / 485 250")
    _split(c,rng,(524,232,15),(579,226,17),(605,232,24),(603,214,20),count=19)
    _lay(c, "533 183 / 543 179 557 184 559 187 / 555 213 558 237 550 265 "
         "/ 544 278 / 540 237 543 214 538 197")
    _split(c,rng,(548,212,16),(550,244,14),(541,278,21),(547,297,10),count=38)
    _split(c,rng,(543,251,14),(546,277,7),(547,280,4),(549,297,1),count=9,cut=True)


def _radiance(c, rng):
    _lay(c, "594 192 / 608 195 615 193 631 188 / 648 184 675 178 708 178 / 716 181 "
         "/ 708 186 / 711 190 / 673 188 623 217 612 220 / 601 214")
    _split(c,rng,(621,204,10),(671,174,28),(698,187,22),(719,171,17),count=31)
    _lay(c, "640 166 / 650 145 670 148 677 164 / 676 171 / 672 169 "
         "/ 654 206 616 259 590 277 / 580 278 / 628 217 646 167")
    _split(c,rng,(660,174,23),(639,217,30),(604,268,17),(581,282,14),count=47)
    _split(c,rng,(591,275,15),(606,260,9),(625,238,3),(648,223,1),count=14,cut=True)
    _lay(c, "635 222 / 643 219 649 224 650 231 / 645 253 650 272 / 642 278 "
         "/ 629 268 / 636 244 633 232")
    _lay(c, "639 221 / 649 210 678 198 684 202 / 702 209 697 216 / 691 224 700 271 691 280 "
         "/ 684 289 639 291 623 294 / 641 287 672 284 675 270 / 675 247 681 220 675 216 "
         "/ 669 217 653 231 643 233")
    _lay(c, "647 239 / 659 232 669 224 676 233 / 678 239 671 241 / 657 249 650 249")
    _lay(c, "645 261 / 660 249 678 245 681 251 / 689 259 / 664 260 648 270")
    _split(c,rng,(683,252,19),(685,290,16),(665,278,5),(618,299,4),count=22)


def _bear(c, rng):
    # A pronounced angular heel, with an almost uninked triangular counter.
    _lay(c, "727 96 / 751 72 760 64 / 775 65 787 86 780 101 "
         "/ 777 102 / 764 100 743 135 / 766 128 782 115 / 792 126 "
         "/ 764 143 738 160 720 166 / 704 161 704 142 / 718 135 745 104 747 87")
    _split(c,rng,(766,94,22),(761,109,24),(718,146,32),(706,149,12),count=29)
    _lay(c, "770 109 / 780 108 801 118 804 131 / 809 144 798 146 / 781 140 773 115")
    _lay(c, "722 181 / 731 164 748 164 749 173 / 734 199 739 230 735 240 "
         "/ 721 234 715 226 716 220 / 723 193 729 181")
    _lay(c, "732 173 / 760 151 773 143 779 148 / 793 155 790 165 "
         "/ 784 187 794 230 785 243 / 778 251 771 246 "
         "/ 764 241 755 219 / 767 229 / 771 201 770 167 / 756 169 735 195")
    _lay(c, "740 192 / 758 175 762 176 / 775 181 / 767 188 747 205")
    _lay(c, "747 214 / 754 201 761 194 / 771 203 / 755 216 743 222")
    _split(c,rng,(738,181,14),(722,191,9),(727,226,24),(730,245,6),count=16)
    _split(c,rng,(787,208,10),(784,226,6),(781,243,29),(773,249,12),count=18,cut=True)
    _lay(c, "847 105 / 864 104 872 113 870 122 / 865 131 830 144 825 144 "
         "/ 825 135 851 116 849 112")
    _lay(c, "802 113 / 813 99 831 104 836 112 / 833 124 824 141 827 150 "
         "/ 833 154 857 143 866 145 / 877 151 871 160 / 848 165 819 174 812 160 "
         "/ 801 148 815 122 810 116")
    _lay(c, "856 170 / 865 190 845 195 829 208 / 826 201 832 187 856 170")
    _lay(c, "808 184 / 813 170 821 168 830 177 / 833 184 822 211 828 219 "
         "/ 832 223 868 219 874 209 / 882 197 887 177 886 155 "
         "/ 890 165 891 188 891 201 / 897 206 903 218 899 225 "
         "/ 886 239 847 237 833 243 / 820 249 806 238 804 225 "
         "/ 807 206 816 189 808 190 / 795 198")
    _split(c,rng,(818,209,18),(811,236,14),(836,227,13),(866,231,14),count=22)
    _split(c,rng,(816,149,14),(809,156,19),(837,168,12),(877,159,11),count=20)
    _split(c,rng,(879,226,19),(886,209,17),(893,196,3),(884,146,7),count=21)
    _split(c,rng,(843,233,13),(840,233,9),(817,249,10),(834,240,5),count=7,cut=True)
    # The four points pick up one another's trajectory and the last opens
    # out into the pale curl. The three dips stay legible in silhouette.
    _lay(c, "718 237 / 705 266 700 273 702 283 / 705 285 / 708 295 721 295 "
         "/ 727 298 734 288 729 277 / 718 253")
    _lay(c, "758 255 / 774 253 777 263 779 278 / 778 291 765 285 "
         "/ 760 275 766 266 751 262")
    _lay(c, "794 251 / 810 251 814 265 816 274 / 811 285 800 281 "
         "/ 795 266 795 262 785 258")
    _lay(c, "827 251 / 851 239 866 251 880 259 / 911 279 949 274 952 238 "
         "/ 956 217 921 197 929 168 / 934 146 961 108 931 79 "
         "/ 959 92 954 121 946 138 / 931 179 972 186 978 218 "
         "/ 989 251 958 294 923 299 / 891 304 859 261 839 265 "
         "/ 825 271 835 283 824 280 / 815 276 820 258 827 251",.87)
    _split(c,rng,(716,280,19),(734,247,5),(765,245,6),(771,282,14),
           (777,249,6),(800,246,8),(807,277,11),(821,242,9),(853,237,13),(883,267,21),
           count=32)
    _split(c,rng,(821,274,7),(836,221,12),(882,286,16),(917,285,40),
           (952,285,38),(996,224,22),(948,184,31),
           (911,145,12),(969,124,12),(927,68,14),count=39)
    _split(c,rng,(839,255,16),(872,252,28),(886,291,13),(929,285,32),
           (961,280,22),(989,221,9),(951,192,11),
           (935,179,8),(929,159,5),(957,118,6),count=8,cut=True)
    _split(c,rng,(915,295,9),(967,315,8),(1004,229,16),(972,203,7),count=13)
    _split(c,rng,(855,249,9),(911,285,5),(951,305,24),(974,266,30),
           count=14,cut=True)


# Left, top, width and height of each working slip. Leave room for the
# splayed bristles beyond the body, especially under the first downbeat.
IMPRINTS = (
    (264, 67, 252, 302, _downbeat),
    (455, 119, 169, 195, _echo),
    (562, 128, 170, 180, _radiance),
    (683, 43, 338, 277, _bear),
)


def _fibre(rng, w, h, span):
    knots = rng.standard_normal((h//span+2,w//span+2), dtype="f")
    return cv.resize(knots,(w,h),interpolation=cv.INTER_CUBIC)


def _mask(alpha):
    return sk.Image.fromarray(alpha.astype("uint8")[:,:,None],
                              colorType=sk.kAlpha_8_ColorType,alphaType=sk.kPremul_AlphaType)


@lru_cache(maxsize=4)
def impression(index):
    """Separate the two long releases from the wet body for their later cue."""
    left,top,width,height,letter = IMPRINTS[index]
    w,h = 4*width,4*height
    surf = sk.Surface(w,h)
    c = surf.getCanvas()
    c.clear(sk.ColorBLACK)
    c.scale(4,4)
    c.translate(-left,-top)
    letter(c,Random(9111+index))
    coverage = surf.pixels()[:,:,1].copy()
    rng = np.random.default_rng(185+index)

    def scatter():
        return (1.9*_fibre(rng,w,h,19)+1.22*_fibre(rng,w,h,9)
                +.95*_fibre(rng,w,h,3)+.49*rng.standard_normal((h,w),dtype="f"))

    y,x = np.indices((h,w),dtype="f")
    edge = cv.remap(coverage,x+scatter(),y+scatter(),cv.INTER_LINEAR)
    # The first and final characters load up with ink. Dilute the centre
    # pair so that the little repeats of the large strokes stay visible.
    pool = _fibre(rng,w,h,98)*.104 + _fibre(rng,w,h,33)*.047 + _fibre(rng,w,h,13)*.025
    soak = (1.34,1.14,1.00,1.26)[index] - y/h*(.61,.52,.55,.63)[index]
    if index==3:
        soak += np.clip((x/w-.4)*.48,-.12,.27)
        soak -= .67*np.maximum(x/w-.58,0)*3
        soak -= .42*np.exp(-((x/w-.73)**2+.64*(y/h-.94)**2)*59)
    shade = np.clip(soak+pool,.19,1.)
    ink = edge*shade
    if index not in (0,3):
        return _mask(ink), None
    # Split the opacity of the same tuft. The late layer lies behind the
    # body, so it fills only the fraction of paper left after the first pass.
    if index==0:
        distance = np.where(x/4+left>390, y/4+top-245, 0)
    else:
        distance = np.where(y/4+top>241, x/4+left-843, x/4+left-904)
    body = np.floor(ink*(1-np.clip(distance/36,0,1)))
    release = (ink-body)*255/np.maximum(1,255-body)
    return _mask(body), _mask(np.minimum(255,release))


# Negative lettering on the paw stamp. The counters are enlarged for a
# 74-pixel round impression. Keep even the narrowest cut visible at half size.
def _carve(c, gestures, ink):
    for stroke in gestures:
        c.drawPath(path(stroke), ink)


def seal(c, ink):
    """Cut 熊 in the left field. Stack 出 and 没 under the right toe."""
    _carve(c, (
        "-25 -9 / -17 -16 -16 -23 / -10 -20 / -14 -18 -18 -13 / -13 -14 "
        "/ -14 -17 / -9 -16 -9 -11 / -12 -10 / -13 -12 / -19 -9 -24 -5",
        "-25 -2 / -23 -6 -18 -6 / -12 -11 -9 -7 / -10 5 -10 9 / -12 13 -17 7 "
        "/ -14 8 / -14 -5 / -20 -2 / -21 7 -24 10 / -26 8",
        "-22 2 / -20 -1 -14 -2 / -13 0 / -21 4",
        "-22 6 / -17 3 -13 3 / -13 5 / -21 8",
        "-8 -20 / -3 -19 / -4 -10 / 1 -10 / 4 -15 4 -9 2 -7 / -9 -4 -8 -10",
        "0 -21 / 3 -18 / -4 -13 -6 -14 / -1 -18",
        "-8 -3 / -3 -5 / -4 4 / -3 6 0 5 / 4 1 / 4 9 0 9 / -6 11 -8 7",
        "0 -6 / 3 -3 / -4 1 -8 1 / -2 -3",
        "-22 12 / -20 19 -24 19 / -27 17 / -23 12",
        "-18 13 / -14 14 -14 18 / -17 19",
        "-12 12 / -7 13 -7 17 / -10 19",
        "-5 11 / 0 10 2 13 3 18 / 0 18",
    ), ink)
    _carve(c, (
        "7 -21 / 11 -20 / 10 -16 / 20 -18 / 21 -22 / 24 -20 / 23 -15 "
        "/ 18 -16 9 -11 / 6 -13",
        "13 -24 / 16 -26 18 -22 / 16 -19 17 -6 / 13 -6",
        "5 -10 / 9 -9 / 9 -5 / 22 -7 / 22 -12 / 26 -10 / 26 -3 / 23 -1 "
        "/ 22 -4 / 13 -3 7 -1 / 5 -2",
        "5 3 / 8 -1 11 3 / 7 5",
        "5 9 / 6 6 9 8 / 7 11",
        "5 15 / 8 16 12 8 / 10 19 / 6 20",
        "14 1 / 20 -1 24 0 / 21 5 / 27 4 / 28 7 / 18 9 18 5 / 19 3 "
        "/ 17 3 / 15 7 11 8",
        "12 10 / 23 7 26 10 / 20 16 13 20 / 12 19 / 20 11 / 13 13",
        "13 14 / 16 12 / 20 15 25 16 / 23 20 / 17 18 13 14",
    ), ink)
    # A short nick below the lettering balances the two blocks.
    _carve(c, (
        "-15 23 / 4 20 13 23 / 11 24 / -5 24 -13 26",
        "-10 26 / -4 25 7 25 / 2 28 / -5 28",
    ), ink)
