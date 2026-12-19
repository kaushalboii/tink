"""Nian at arm's length. Project landmarks around the neck, then ink in depth order."""

from dataclasses import dataclass
from math import cos, hypot, radians, sin

from xcm.engine.canvas import Matrix, Path
from xcm.engine.brush import ease, place
from .strokes import K, RED, W, hair, mark, oval, wash
from .silk import lock

INK = 0x08070C
SILVER = 0x86808A


@dataclass(frozen=True)
class View:
    yaw: float   # degrees to camera right
    pitch: float  # degrees down

    def project(self, x, y, z):
        """Orthographic view. The sockets are recessed behind the bridge."""
        a, b = radians(self.yaw), radians(self.pitch)
        depth = z*cos(a) - x*sin(a)
        return x*cos(a) + z*sin(a), y*cos(b) + (depth-84)*sin(b)

    def socket(self, side):
        x, y = self.project(49*side, 1+12*self.profile, 87-19*self.profile)
        # Each lid follows its own tangent. The far lid vanishes behind the nose.
        lateral = cos(radians(self.yaw + 28*side))
        return x, y, max(0, lateral/.883)*(1-ease((abs(self.yaw)-82)/8))

    def contour(self, side, height, radius, back, front):
        """Contact of the viewing ray with an elliptical horizontal section.

        Project the tangent point itself so its depth contributes to the nod.
        The outline slides over the jaw as the head rotates.
        """
        a = radians(self.yaw)
        half = (front-back)/2
        dx, dz = radius*cos(a), half*sin(a)
        k = side/hypot(dx, dz)
        return self.project(radius*dx*k, height, (front+back)/2 + half*dz*k)

    def jaw(self, side):
        # Taper mostly below the eye. Keep the depth of the chin in profile.
        return (self.contour(side, 39, 81, -42, 96),
                self.contour(side, 72, 56, -23, 81),
                self.contour(side, 94, 32, 9, 71),
                self.contour(side, 112, 11, 48, 68))

    @property
    def profile(self):
        return ease((abs(self.yaw)-35)/40)

    @property
    def relief(self):
        """The bridge clears the far cheek, then vanishes behind the near cheek."""
        return ease((abs(self.yaw)-46)/25)*(1-ease((abs(self.yaw)-86)/14))

    def nose(self):
        """Slide the nasal root and tip along the visible side of the head."""
        side = -1 if self.yaw < 0 else 1
        r = self.relief
        root = self.contour(side, 13, 93, -46, 97-11*r)
        tip = self.contour(side, 39+14*r, 81, -42, 96+5*r)
        return root, tip

    def ear(self, side):
        return (self.project(side*87, 5, 5),
                self.project(side*151, -39, -52),
                self.project(side*92, 39, -7))


def _throat(c, view, hinge, weight):
    """The shadow turns down the throat after leaving the underside of the chin."""
    if view.yaw <= 28:
        return
    x, y = hinge
    roll = ease((view.yaw-28)/39)
    # The raised collar comes up earlier in the waking view than during the clasp.
    drop = 28 if weight > 1 else 43
    neck = (x-28*roll, y+drop)
    bend = (x-15, y-1, neck[0]+3, neck[1]-14)
    # A single dark stroke at the jaw, with a lighter broken return into
    # the collar. Let the white of the neck show through between the tips.
    tint = wash(x+9,y,x+16,y+drop,0x221F29,0x6C656B,0xC7BFC1)
    for i in range(9):
        u = i/8
        h = drop*(1-.17*u)+2*sin(i*2.7)
        hair(c,(x+39*u,y-4,x-4+49*u,y+3,x-16+57*u,y+h*.61,
                x-21+62*u,y+h),tint,20-7*u,2,roll*(209-88*u))
    hair(c, (x, y, *bend, *neck), INK, 4.4*weight, 2, 240*roll)


def _head(c, view, skin, weight):
    """Paint the head facing right. Return the mask for eyes and lips."""
    profile, relief = view.profile, view.relief
    near, far = view.jaw(-1), view.jaw(1)
    part = view.project(0, -142, 78)
    chin = view.project(0, 116, 58)
    temple = view.contour(-1, 0, 96, -51, 101)
    brow = view.contour(1, -54, 93, -47, 100)
    root, tip = view.nose()
    x, y = root
    u, v = tip
    # A smooth cheek seen head on. The nose and the two lips only break
    # this silhouette when the bridge clears the far eye.
    outer = Path().moveTo(*brow)
    outer.cubicTo(brow[0]+12-10*profile, brow[1]+29, x+4-4*profile, y-18, *root)
    outer.cubicTo(x-3+3*profile, y+13, u+5-13*relief, v-9, *tip)
    j, k = far[1]
    # The rounded pad beside the mouth becomes visible in three-quarter
    # view, before the notch of the upper lip replaces it in profile.
    pad = sin(2*radians(view.yaw))**2*(1-profile)
    j += 2*(1-profile)+9*pad
    slope = 5-4*relief
    outer.cubicTo(u-6+7*relief, v+11-7*relief, j+2*slope, k-12, j+slope, k-6)
    outer.cubicTo(j, k, j+3*relief, k, j-slope, k+6)
    outer.cubicTo(j-3*slope, k+18, far[2][0]+6*pad-5*relief, far[2][1]+6, *far[3])
    outer.quadTo(chin[0]+4, chin[1], *chin)
    # A single tangent at the angle of the jaw. As the ear rotates
    # forward, the underside rolls up into the neck.
    under = Path().moveTo(*chin)
    hinge = (near[2][0]-4+18*profile, near[2][1]+2+4*profile)
    a, b = hinge
    slope = 9-6*profile
    under.cubicTo(chin[0]-11, chin[1], a+12, b+slope, *hinge)
    under.cubicTo(a-22, b-22*slope/12, near[1][0]-16, near[1][1]-7, *near[0])
    under.quadTo(temple[0]+5, temple[1]+19, *temple)
    outline = Path().addPath(outer, Matrix.Translate(0, 0))
    outline.value.connectPath(under.value)
    outline.cubicTo(temple[0]-10, -87, part[0]-87, -124, *part)
    outline.quadTo(brow[0]-3, -100, *brow).close()
    _throat(c, view, hinge, weight)
    mark(c, outline, skin)
    # Leave paper at the neck. In the close-up, let the change from skin
    # to grey do most of the work. Keep more weight on the profile.
    mark(c, outer, 0x342432, (1.27+.69*profile)*weight, 118+86*profile)
    mark(c, under, 0x48303B, 1.08*weight, 68*(1-profile))
    hair(c, (*near[0], near[1][0]-12, near[1][1]-5, a-19, b-17, a+3, b+3),
         K, 2.35*weight, 1, 172*(1-profile))
    cx, cy = chin
    hair(c, (cx-22,cy-9+5*profile,cx-4,cy+3,cx+5,cy+3,cx+20-8*profile,cy-10),
         K, 2.85*weight, 1, 214+22*profile)
    with place(c):
        c.clipPath(outline, doAntiAlias=True)
        hair(c, (*temple, *near[0], *near[1], *near[3]), 0xA27D82, 34, 2, 48*profile)
        hair(c, (*temple, temple[0]+26, -69, part[0]-44, -58, *part), 0x68555A, 79, 2, 24)
    return outline


def mane(c, t, yaw, lag, wound):
    """The roots travel with the crown. The shoulder curls see an earlier yaw."""
    turn, trail = sin(radians(yaw)), sin(radians(lag))
    with place(c, -27*turn, 0):
        silk = wash(0, -73, 0, 387, INK, 0x332D34, 0x847D81, 0xC7BEC2)
        for side in (-1,1):
            with place(c,flip=side<0):
                fold = max(0,side*turn)
                drag = side*(turn-trail)
                c.scale(1-.69*fold,1)
                mark(c, "-11 -181 C142 -201 157 -75 146 8 Q136 87 186 184 "
                     "C261 317 163 346 208 489 Q151 463 147 379 Q117 408 124 478 "
                     "C65 407 80 309 -11 290Z",silk)
                wind = 13*sin(t*2.76+side)-35*side*trail-42*drag
                lag_y = 24*sin(t*2.76+side-1.24)+17*drag
                tip = 359+lag_y+22*wound
                # Leave paper in the crook between the nape and the shoulder.
                lock(c,(91,-29,223,42,104,132,213,169,
                        283+wind,194,294+wind,260,245+wind,tip),128,4+side,.33)
                lock(c,(56,9,126,158,193+wind,136,249+wind,187,
                        321+wind,252,229+wind,tip,267+wind,tip+93),77,9+side,.31)
                lock(c,(100,-49,101,103,222+wind,111,252+wind,146,
                        282+wind,178,324+wind,218,309+wind,291+lag_y),58,2+side,.52)
                lock(c,(105,54,67,191,284+wind,294,351+wind,213+lag_y),
                     82 if side<0 else 39,7+side,.67)
                lock(c,(71,30,109,236,210+wind,392,298+wind,244+lag_y),
                     81 if side<0 else 31,5,.44)
                # The outer end flicks first, then the longer underside settles.
                bend = max(0,-side*turn)
                lift = 48*bend
                lock(c,(72,-78,140,-93,226,-102,257+wind*.37-lift,22+lag_y*.43-lift),81,6,.41)
                lock(c,(89,-52,182,-55,189,-3,167,44,
                        130,124,268+wind,168-lift,285+wind,56+lag_y-lift),74,8,.43)
                lock(c,(78,-49,159,-106,258+wind*.4-lift,12,217+wind,77+lag_y-lift),59,1,.49)
                hair(c,(101,-61,225,-90,270+wind-lift,56,231+wind,81+lag_y-lift),K,9,2)
                hair(c,(112,35,193,168,340+wind,97-lift,282+wind,51+lag_y-lift),K,8,2)
                hair(c,(147,45,130,222,377+wind,163,318+wind,230+lag_y),K,14,2)


def _lid(c, blink, gaze, look, surprise, width, profile, prayer):
    """Wrap the lids about a round iris. The near pupil turns into a narrow ellipse."""
    if prayer and blink == 1:
        # A closed lid is one uninterrupted seam. The cinnabar above
        # it thins out before the lashes sweep up at the outer corner.
        with place(c, 0, 6):
            mark(c, "-28 7 C-11 -5 17 10 38 -20 Q28 13 -28 7", RED, a=176)
            hair(c, (39,-21,18,9,-12,-5,-28,7), RED, 8, 2, 132)
            hair(c, (26,-9,16,-1,-9,0,-24,6), RED, 13, 1, 64)
            mark(c, "-29 8 C-9 -1 11 16 38 -19 Q26 13 -6 8 Q-20 6 -29 8", INK)
            hair(c, (32,-9,22,9,3,6,-26,7), INK, 5.8, 2)
            hair(c, (-28,2,-25,-6,-20,-9,-12,-12), K, 2, 1)
            mark(c, "-34 -22 Q-19 -41 40 -48 Q-1 -41 -34 -22", INK)
            hair(c, (-33,-22,-24,-32,2,-41,42,-49), INK, 9, 2)
        return
    open_eye = 1-blink
    upper = 8-(26+5*surprise)*open_eye
    lower = 8+(11+5*surprise)*open_eye
    corner = -18+7*blink+8*profile
    lash = (-31, 8, -17, upper-1, 17, upper+4*blink, 36, corner)
    if open_eye:
        opening = Path().moveTo(-31, 8).cubicTo(*lash[2:]).cubicTo(28, lower, -6, lower, -31, 8)
        mark(c, opening, W)
        with place(c):
            c.clipPath(opening, doAntiAlias=True)
            r = 13.3-1.4*surprise
            x, y = -3+gaze*10-3*profile, look*6.2-1
            with place(c, x, y):
                c.scale(min(1.35, 1/max(.1, width))*(1-.32*profile), 1)
                oval(c, 0, 0, r, r, wash(0, -r, 0, r, INK, 0x675B60, 0xBAB2B5))
                oval(c, 0, 0, r, r, K, 189, 1.7)
                oval(c, 0, -1, r*.49, r*.67, K)
                oval(c, 3, -4, 2.8, 2.8, W)
                oval(c, -5, 6, 1.3, 1.3, W, 190)
        hair(c, (35, corner, 29, lower, 0, lower, -21, 11), K, 3, 1, 216*open_eye)
    hair(c, (-30, 7, -20, upper-9, 22, upper+3, 43, corner-14), RED, 10, 2)
    hair(c, (43, corner-8, 22, upper+5*blink, -15, upper-4, -32, 11), INK, 8, 2)
    hair(c, (7, upper+3, 27, upper+3, 32, corner, 48, corner-17), K, 4, 2)
    ridge = -34-10*surprise+14*prayer
    hair(c, (-36, ridge, -22, ridge-12, 16, -44, 42, -48+6*surprise), K, 9, 2)
    hair(c, (-36, ridge+1, -28, ridge-10, 3, ridge-17, 33, -46), K, 3, 1)
    hair(c, (-32, 6, -30, -2, -24, -8, -15, -11), K, 1.8, 1, 210*blink)


def _ear(c, t, view, side, skin, swing):
    """The root is on the temple, the ear tip stands behind it in depth."""
    (a, b), (x, y), (u, v) = view.ear(side)
    fold = ease((side*view.yaw-16)/28)
    if fold >= 1:
        return
    with place(c, a, b, flip=side < 0):
        x, y, u, v = side*(x-a), y-b, side*(u-a), v-b
        # The front edge passes in front of the root at the back view.
        contour = Path().moveTo(-7, 1).quadTo(x*.32, y*.5, x, y)
        contour.cubicTo(x*.79, y*.23, x*.7, v-6, u-6, v+3)
        mark(c, contour, skin)
        hair(c, (-6, 4, 2, -9, .5*x, .68*y, x, y), K, 4.9, 1)
        mark(c, contour, K, 1.8)
        hair(c, (3, 22, 9, -1, x*.56, y*.49, x*.71, y*.63), K, 3.5, 1)
        hair(c, (4, 24, 17, 5, 22, 14, x*.4, y*.25), K, 2.1, 1)
        with place(c, u, v-2, 1, 4*sin(5*t+side) + side*swing):
            hair(c, (0, 0, 3, 15, -2, 35, 0, 44), K, 1.9, 1, 255*(1-fold))
            oval(c, 0, 44, 11.7, 11.8, 0xA7222C, 255*(1-fold))
            oval(c, -1, 41, 8, 8, RED, 183*(1-fold))


def _crown(c, t, view, lag, close, direction):
    """Hair part and temple roots travel with the head. Tips follow the nape."""
    turn = sin(radians(view.yaw))
    behind = ease((view.yaw-69)/39)
    profile = ease((view.yaw-28)/57)
    px, py = view.project(0, -137, 79)
    for side in (-1,1):
        with place(c, px, py, flip=side<0):
            near = side<0
            fold = side*turn
            near_lift = max(0,-fold)
            far_fold = max(0,fold)
            swing = side*lag+9*sin(2.8*t+side*direction)
            # Frame the cheek in profile. The near arch covers the temple,
            # the far lock draws down beside the bridge.
            c.scale(1-.55*far_fold+.31*near_lift, 1-.13*far_fold)
            drop = (9*profile+41*behind) if near else 39*profile
            mark(c,f"-3 -3 Q91 53 111 {99+drop} "
                 "C167 28 116 -97 22 -59 Q7 -57 -3 -33Z",INK)
            h = 49+drop
            extent = 161+near_lift*22-17*close
            rise = 15*sin(3.3*t+direction*side)-8*near_lift
            glint = (.86 if side*direction<0 else .5)*(.59 if close else 1)
            lock(c,(1,-11,66,-85,129,12,extent+swing*.7,-37+rise),78,
                 7+side*direction,glint,loose=.39)
            lock(c,(0,-16,65,-50,122,48,extent+swing*.3,h-48+rise),79,
                 2+side*direction,.26 if close else .56,loose=.5)
            lock(c,(10,-7,53,-25,61,h+49,122,h+21,
                    161,h+3,168,h+21,189+swing*.38,h-23+rise),71,
                 4+side*direction,.39,loose=.42)
            if not close:
                lock(c,(52,-17,123,-11,106,81,183,h+14,
                        217,h+2,219,h-12,226+swing,h-19+rise),59,
                     2+side*direction,.51)
                lock(c,(79,1,202,1,134,96,245+swing,104+rise),49,2,.38)
            # A thin reflection turns through the dark part, opposite the ear.
            lock(c,(2,-9,41,22,61,102+drop,135+swing*.22,76+drop),
                 53 if near else 45,8+side*direction,.61,loose=.36)
            hair(c,(0,-24,53,-79,86,-2,127,-31),SILVER,9,2,143)
            hair(c,(0,-18,31,-66,79,-14,119,-17),W,5,1,139*glint)
            hair(c,(1,-7,33,15,73,101+drop,149,62+drop),K,6,2)
            if not near and profile:
                # Curl the far bang out from the forehead, then fall outside the eye.
                lock(c,(13,-14,112,-19,176,43,147,106,
                        125,132,116,139,153+swing,165),57*profile,6,.76)
                hair(c,(14,-11,99,-36,207,121,122+swing,168),INK,17*profile,2)
            if near:
                hair(c,(1,-6,41,-110,172,-29,196+swing,-29+rise),INK,14,2)
                hair(c,(8,-9,39,-39,129,-29,159+swing,-11+rise),W,5,2,105*glint)
    if profile:
        ear, _, lobe = view.ear(-1)
        if close:
            # Turn one lock over the forehead and into the shadow beyond
            # the nose. Leave the leading edge of the lips in the clear.
            arc = (px+3,py-10,px+47,-120,133,-56,122,-3,
                   117,23,104,31,108+lag,47)
            lock(c,arc,66*profile,2,.5,loose=.27)
            hair(c,(px+5,py-4,px+33,-77,89,-75,103,16),INK,13*profile,2)
        lock(c,(px+4,py-1,px-61,py-99,ear[0]-95,-143,
                ear[0]-121,-61,ear[0]-148,-3,lobe[0]-39,63,
                lobe[0]-35+lag,lobe[1]+61),84*profile,2,.41)
        lock(c,(px+7,py-21,px-84,py-97,ear[0]-59,-121,ear[0]-121,-47),
             83*profile,4,.87)
        lock(c,(px-2,py-7,px-15,py+58,ear[0]-21,-63+49*behind,ear[0]-74,-92),
             76*profile,7,.68)
        if behind:
            lock(c,(px+8,py,px-8,py+73,ear[0]+23,57,
                    ear[0]-54,-86),96*behind,3,.31,loose=.48)
    with place(c,px,py,flip=direction<0):
        # Short asymmetrical curls break the part.
        tip = 8*sin(2.91*t-direction)
        hair(c,(0,-32,2,-103,-61,-113,-104+tip,-76),INK,10,2)
        hair(c,(1,-34,27,-92,74,-101,85,-74+tip),K,5,1)
        hair(c,(5,-49,14,-99,62,-121,93+tip,-94),INK,9,2)


def _tresses(c, view, t, lag, prayer):
    px, py = view.project(0, -137, 79)
    profile = ease((view.yaw-23)/54)
    for side in (-1,1):
        temple = view.project(side*105,-33,27)
        u,v = view.project(side*103,57,4)
        sway = side*8*sin(t*3.2+side)+lag*.68
        if side>0:
            u += 131*profile
        # The forelock curves across the cheek with one broad strand and a
        # finer reflected edge. The near root recedes with the temple.
        a = temple[0]+side*41+profile*(79 if side>0 else 0)
        h = v+36
        if prayer:
            p = view.project(69*side,-49,81)
            if side < 0:
                # A single loose hair crosses the near temple and lashes
                # as the head turns. Carry its pale end past the ear.
                shift = ease(view.yaw/46)
                curl = (px,py,px-72+91*shift,-94,a+4+14*shift,-4,u+21*shift,h-27)
                hair(c,curl,INK,4.6,2,164+80*shift)
                hair(c,(u+21*shift,h-27,a+4+14*shift,0,px-72+91*shift,-89,px,py),SILVER,3,1,136)
            else:
                hair(c,(px,py,px+56,-113,p[0]+6,-66,p[0]-9,-22),INK,4.3,2)
        else:
            hair(c,(px,py,px+side*26,-60,a,-14,u+sway,h),INK,4,2)
            hair(c,(px+3*side,py-2,px+side*33,-68,a+5*side,-18,u+sway+6,h-9),
                 SILVER,2.6,1,196)
        if side<0:
            ear, _, lobe = view.ear(-1)
            if not prayer:
                hair(c,(px,py+4,px+18,-75,ear[0]-79,15,lobe[0]+lag,112),
                     K,3.1,2,165*(.5+.5*profile))
            hair(c,(ear[0]-11,5,ear[0]-26,45,lobe[0]-11,71,lobe[0]+lag+3,113),
                 W,1.8,2,154)


def portrait(c, t, view, lag, blink, gaze, look, smile, mouth, wound, surprise, *, prayer=False):
    direction = -1 if view.yaw < 0 else 1
    with place(c, flip=direction < 0):
        _turned(c, t, View(abs(view.yaw), view.pitch), direction*lag, blink,
                direction*gaze, look, smile, mouth, wound, surprise, prayer, direction)


def _turned(c, t, view, lag, blink, gaze, look, smile, mouth, wound, surprise, prayer, direction):
    angle = radians(view.yaw)
    turn, depth = sin(angle), cos(angle)
    swing = .63*(view.yaw-lag)
    profile = ease((view.yaw-38)/40)
    hidden = ease((view.yaw-83)/10)
    face_light = wash(-32*turn, -98, 15*turn, 108, W, 0xF0DDDA, 0xFAEFEC, W)
    with place(c, -39*turn, -67):
        oval(c, 0, -26, 142-16*turn, 112, INK)
        oval(c, -17*turn, 3, 108-16*turn, 102, INK)
    clip = _head(c, view, face_light, 1 if prayer else 1.33)
    with place(c):
        c.clipPath(clip, doAntiAlias=True)
        for side in (-1, 1):
            x, y, width = view.socket(side)
            if width < .025:
                continue
            with place(c, x, y, flip=side < 0):
                c.scale(width, 1-.15*profile)
                _lid(c, blink, side*gaze, look, surprise, width, profile, prayer)
        if wound:
            for side in (-1, 1):
                if side>0 and view.yaw>36:
                    continue
                x, y = view.project(66*side, 32, 61)
                with place(c, x, y, flip=side < 0):
                    mark(c, "-15 1 L15 9 M5 -1 L21 4", K, 2, 169*(1-ease((side*view.yaw-8)/28)))
            x, y = view.project(-31, 84, 68)
            mark(c, f"{x} {y} L{x-11} {y+5} M{x+10} {y+3} L{x+7} {y+7}", K, 2, 163)
        if depth > 0 and view.yaw<84:
            mx, my = view.project(0, -20, 97)
            with place(c, mx, my):
                c.scale(depth, 1)
                mark(c, "0 3 C-4 -19 -19 -50 0 -73 C17 -47 6 -32 0 3",
                     wash(0, -66, 0, 2, 0xDF756D, RED, 0xE0554F))
        bridge, seam = view.project(0, 12*profile, 98-16*profile)
        hair(c, (bridge, seam+5, bridge-1, seam-3, bridge, seam-12,
                 bridge+3*turn, seam-19), K, 2.7, 1, (144 if prayer else 221)*(1-profile))
        x, y = view.project(0, 41+11*profile+7*prayer, 111-11*profile)
        with place(c, x-4*turn, y, flip=not prayer or turn>.25):
            hair(c, (-5, -3, -4, 2, -3, 5, 4, 6), K, 5, 1, 255*(1-profile))
        if hidden < 1:
            x, y = view.project(0, 73+3*profile, 91-15*profile)
            with place(c, x+4*profile-6*sin(2*angle)**2, y+3*prayer):
                c.scale(.4+.6*depth, 1-hidden)
                if mouth:
                    oval(c, 0, 0, 14, 8*mouth, 0x594045)
                    oval(c, 0, 1, 8, 5*mouth, W)
                half = 19-8*turn if prayer else 18
                hair(c, (-half, -6*smile, -5, 4*smile-8*mouth-prayer, 6, 4*smile-8*mouth-prayer,
                         half, -6*smile), INK, 3.4 if prayer else 3.9, 1)
    _crown(c, t, view, swing, prayer, direction)
    # A receding ear disappears behind the cheek, including the dangling bead.
    # At the frontal crossing both ears meet the same silhouette.
    for side in (-1,1):
        with place(c):
            distance = 160*ease(-side*view.yaw/48)
            if distance < 160:
                outside = Path().addPoly([(-230,-140),(230,-140),(230,200),(-230,200)], True)
                outside.value = outside.value.subtracted(clip.value.translated(distance, 0))
                c.clipPath(outside, doAntiAlias=True)
            _ear(c, t, view, side, face_light, swing)
    _tresses(c, view, t, swing, prayer)
