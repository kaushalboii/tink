"""Evening crossing. An original, self-contained study in washes and flying ink."""
from math import cos, pi, sin
import random
import subprocess

import cv2 as cv
import numpy as np
import skia as sk

from .timeline import FPS, H, OUTPUT, W

FRAMES = 168
PAPER = (248, 243, 229)
INK = (21, 38, 40)


def _paint(rgb=INK, alpha=255, width=0):
    paint = sk.Paint(Color=sk.ColorSetARGB(int(alpha), *rgb), AntiAlias=True)
    if width:
        paint.setStyle(sk.Paint.kStroke_Style)
        paint.setStrokeWidth(width)
    return paint


def _shape(c, pts, rgb=INK, alpha=255):
    c.drawPath(sk.Path().addPoly(pts, True), _paint(rgb, alpha))


def _noise(rng, h, w, dx, dy):
    knots = rng.standard_normal((int(h / dy)+2, int(w / dx)+2), dtype=np.float32)
    return cv.resize(knots, (w, h), interpolation=cv.INTER_CUBIC)


def _pigment(rgb, opacity):
    return rgb, np.clip(opacity * 255, 0, 255).astype(np.uint8)


def _print(pixels, pigment, x, y, scale=1):
    """Project only the coverage channel and composite on a clipped rectangle."""
    rgb, mask = pigment
    l, r = max(0, int(x)-1), min(W, int(x+scale*mask.shape[1])+2)
    top, bottom = max(0, int(y)-1), min(H, int(y+scale*mask.shape[0])+2)
    box = pixels[top:bottom, l:r]
    transform = np.array([[scale, 0, x-l], [0, scale, y-top]], np.float32)
    alpha = cv.warpAffine(mask, transform, (r-l, bottom-top), flags=cv.INTER_LINEAR)
    weight = cv.merge([alpha]*4)
    cv.multiply(box, cv.bitwise_not(weight), dst=box, scale=1/255)
    cv.multiply(weight, (*rgb,255), dst=weight, scale=1/255)
    cv.add(box, weight, dst=box)


def _ridge(seed, contour, floor, density, falloff, tint):
    """Displace a ridge horizontally, then comb its surface along the rock grain."""
    rng = np.random.default_rng(seed)
    xx, yy = zip(*contour)
    left, w = min(xx), max(xx) - min(xx)
    top = min(yy)-75
    h = floor - top + 42
    y, x = np.ogrid[top:top+h, left:left+w]
    y, x = y.astype('f'), x.astype('f')

    def wash(dx, dy):
        return _noise(rng, h, w, dx, dy)

    # Give the face a long twisting grain, with broken, dry edges at the crest.
    bow = 13 * wash(79, 98) + 3.3 * wash(22, 34) + .92 * wash(4, 8)
    comb = x + .46*bow + (y - top) * (.12 + .08*wash(131, 107))
    height = np.interp((x + bow).ravel(), xx, yy).reshape(h, w).astype('f')
    d = y - height + wash(26, 52) * 9 + wash(8, 9) * 3 + wash(2, 3) * 1.5
    shape = np.clip(d / 1.8 + .45, 0, 1)
    # Multi-scale streaks follow the displaced coordinate, not screen rows.
    veins = cv.remap(wash(24, 61) * .77 + wash(7, 54) * .48 + wash(2, 17) * .27,
                     comb-left, np.broadcast_to(y-top, shape.shape), cv.INTER_LINEAR,
                     borderMode=cv.BORDER_REFLECT)
    grain = rng.standard_normal(shape.shape, dtype='f')
    shade = .75 + .18 * veins + .15 * wash(52, 34) + .045 * grain
    shade += np.exp(-np.abs(d) * .07) * .19
    shade -= np.maximum(0, .64 - veins + .36 * grain) ** 2 * .034
    # Granulation and broken contour marks along the drier faces.
    line = wash(20, 40) + .35*wash(6, 10) + veins*.17
    shade += .17 * np.exp(-12 * np.abs(line + .06 * grain))
    spotted = wash(2, 1.3) + .74*wash(14, 7) + .013*d
    shade += .36 * (spotted > 2.14 + .018*d)
    shape += .7 * ((spotted > 2.02) & (d > -16) & (d < 0))
    base = np.clip((floor-y + wash(138, 21)*19 + wash(46, 10)*5) / falloff, 0, 1)
    ink = density * shape * base * np.clip(shade, .08, 1)
    ink = .8 * ink + .2 * cv.GaussianBlur(ink, (11, 11), 1.8)
    return _pigment(tint, ink), left, top


def _brush(c, rng, points, width, rgb, opacity):
    """Bark and branches in one tapered stroke with a few bristle gaps."""
    if width > 1:
        joints = [points[0]]
        for x, y in points[1:]:
            u, v = joints[-1]
            rough = min(width*.43 + 1.5, (abs(x-u)+abs(y-v))*.13)
            joints.extend([(u + (x-u)*p + rng.uniform(-rough, rough),
                            v + (y-v)*p + rng.uniform(-rough, rough)) for p in (.27, .64)])
            joints.append((x, y))
        points = joints
    start = points[0]
    for i, end in enumerate(points[1:]):
        x, y = start
        dx, dy = end[0]-x, end[1]-y
        length = max(1, (dx*dx+dy*dy)**.5)
        a = .52*width*(1-i/len(points))
        b = a-.52*width/len(points)
        u, v = -dy/length, dx/length
        _shape(c, [(x-u*a,y-v*a), (x+u*a,y+v*a), (end[0]+u*b,end[1]+v*b),
                   (end[0]-u*b,end[1]-v*b)], rgb, opacity)
        c.drawCircle(x, y, a, _paint(rgb, opacity))
        if a > 2:
            for _ in range(3):
                k = rng.uniform(-.95, .95)
                c.drawLine(x+u*a*k, y+v*a*k, x+dx*.85+u*b*k, y+dy*.85+v*b*k,
                           _paint(PAPER, rng.randrange(27, 97), rng.uniform(.3, .9)))
        start = end


def _tuft(c, rng, x, y, size, rgb):
    """A fan of needles in overlapping, uneven ink clusters."""
    for _ in range(11):
        u = rng.uniform(-1, 1)
        x0, y0 = x + u*size*.86, y + (u*u + rng.uniform(-1, .4))*size*.21
        length = size * rng.uniform(.22, .42)
        pts = []
        for _ in range(23):
            angle = rng.uniform(-1.75, 1.75)
            r = rng.uniform(.44, 1.24)*length
            pts.extend([(x0, y0), (x0+sin(angle)*r*1.25, y0-cos(angle)*r)])
        c.drawPoints(sk.Canvas.kLines_PointMode, pts,
                     _paint(rgb, rng.randrange(105, 243), max(.65, .032*size)))


def _pine(c, rng, trunk, width, crown, rgb=INK):
    _brush(c, rng, trunk, width, rgb, 244)
    for j, (x, y) in enumerate(trunk[2:]):
        scale = crown*(1 - .55*j/(len(trunk)-2))
        direction = -1 if j % 2 else 1
        reach = direction*scale*rng.uniform(.7, 1.04)
        tip = x+reach, y - rng.uniform(.06, .32)*scale
        joint = x+.5*reach, y+rng.uniform(-.16, .07)*scale
        _brush(c, rng, [(x, y), joint, tip], .33*width, rgb, 255)
        for k in range(4):
            xx = joint[0]+reach*(k/4-.18)
            yy = tip[1]+rng.uniform(-.18, .1)*scale
            _brush(c, rng, [joint, (xx, yy)], .095*width, rgb, 237)
            _tuft(c, rng, xx, yy, rng.uniform(.20, .37)*scale, rgb)
    _tuft(c, rng, *trunk[-1], crown*.41, rgb)


def _grove(near, terrain):
    rng = random.Random(452)
    board = sk.Surface(W + 200, H)
    c = board.getCanvas()
    c.clear(sk.ColorTRANSPARENT)
    c.translate(100, 0)
    if near:
        _pine(c, rng, [(-23,644), (33,577), (94,542), (136,463), (183,451),
                       (204,402), (253,364), (309,365), (370,322)], 32, 157)
        _pine(c, rng, [(72,706), (166,581), (201,553), (210,519),
                       (269,506), (301,467)], 14, 90)
    else:
        for x, y, h in [(1160,434,99),(1006,456,52),(1074,445,72),(1222,431,47),
                        (1147,446,151),(1272,468,81),(991,458,31),(917,464,22)]:
            trunk = [(x - .39*h*i/6 + rng.uniform(-.05,.05)*h, y-h*i/6)
                     for i in range(7)]
            trunk[0] = (x, y+19)
            _pine(c, rng, trunk, h*.062, h*.42, (36, 55, 55))
    painted = board.toarray(colorType=sk.kRGBA_8888_ColorType, alphaType=sk.kPremul_AlphaType)
    alpha = cv.subtract(painted[:, :, 3], cv.subtract(painted[:, :, 0], 36))
    # Let tree roots dissolve inside the rock's upper edge.
    (_, land), left, top = terrain
    ground = cv.warpAffine(land, np.array([[1,0,left+100],[0,1,top]], np.float32),
                           (W+200,H))
    alpha[ground > 20] = 0
    x, y, w, h = cv.boundingRect(alpha)
    return (INK if near else (36,55,55), alpha[y:y+h,x:x+w].copy()), x-100, y


def _sun():
    rng = np.random.default_rng(741)
    y, x = np.ogrid[-94:94, -94:94]
    bleed = _noise(rng, 188, 188, 6, 9)
    absorb = _noise(rng, 188, 188, 23, 5)
    edge = 79 - np.hypot(x, y) + .87*bleed
    opacity = np.clip(.89 + .035*absorb + .027*bleed - y/800, 0, .98)
    opacity *= np.clip(.52 + edge * .53, 0, 1)
    return _pigment((216, 50, 29), opacity)


def _haze():
    rng = np.random.default_rng(868)
    y = np.arange(236, dtype='f')[:, None]
    streaks = _noise(rng, 236, 1680, 155, 24) + .3*_noise(rng, 236, 1680, 86, 9)
    haze = np.maximum(0, .34 + streaks*.3)*np.sin(y * pi / 236)**2
    return _pigment((252, 248, 239), haze)


def _paper():
    rng = np.random.default_rng(3749)
    grain = rng.standard_normal((H, W), dtype='f')
    grain += .65*_noise(rng, H, W, 3, 3) + .67*_noise(rng, H, W, 40, 38)
    grain += .38*_noise(rng, H, W, 11, 2)
    return _pigment((75, 54, 34), .032 + .016*grain)


def _reflection():
    """Washes broken by horizontal ripples below the island."""
    rng = np.random.default_rng(763)
    y, x = np.ogrid[0:214, 0:620]
    rough = _noise(rng, 214, 620, 90, 1.3)
    reflected = .38 + .19*rough + .23*_noise(rng, 214, 620, 22, 85)
    d = (.36*x-y+14*rough)*.011
    fade = np.clip(d, 0, 1) * np.exp(-y/74) * np.minimum(1, y/32)
    return _pigment((30,63,68), reflected*fade)


def _flock(c, t):
    # The two wings foreshorten in opposite directions. Stagger the downstrokes.
    for i, (dx, dy, size) in enumerate([
        (0, 0, .89), (83, -31, .63), (116, 14, 1.), (180, 52, .82),
        (200, -45, .55), (223, 22, .66), (296, 41, .76), (344, 7, .42)
    ]):
        phase = i*1.7 + t*(6.1+.17*i) + .64*sin(t*2.4+i)
        x = 1020 - t * 109 - .76*t*t + dx + 7*sin(t + i)
        y = 231 - 68*sin(t*.36) + dy + 10*sin(.8*t+i) - 1.4*sin(phase)
        scale = size*(.83 + .06*t)
        c.save()
        c.translate(x, y)
        c.scale(scale, scale)
        c.rotate(9*cos(t*.45+i))
        for side in (1, -1):
            lift = sin(phase-.18*side)
            elbow = side*12, -6 - 3*side - 9*lift
            tx = side*(19 + 11*abs(cos(phase))) + 4
            ty = -30*sin(phase-.52) - 6*side
            a, b = elbow
            # Offset the leading and trailing edges along the local normal,
            # so the narrow wing stays connected near a vertical downstroke.
            span = [(0,0,2.2), (.53*a,.72*b,2.4), (a,b,2.5),
                    (.56*tx+.44*a,.57*ty+.43*b-1,1.7), (tx,ty,0)]
            lead, trail = [], []
            for j, (u, v, width) in enumerate(span):
                u0, v0, _ = span[max(j-1,0)]
                u1, v1, _ = span[min(j+1,4)]
                du, dv = u1-u0, v1-v0
                k = width / (du*du + dv*dv)**.5
                lead.append((u+dv*k, v-du*k))
                trail.append((u-dv*k, v+du*k))
            _shape(c, lead + trail[::-1], INK, 210 if side == 1 else 249)
        _shape(c, [(-21,-2), (-14,-4), (-11,-4), (-8,-2), (4,-2), (16,2),
                   (8,3), (1,2), (-5,2), (-12,-2)])
        c.restore()


def _lake(c, t):
    rng = random.Random(346)
    for _ in range(340):
        x, y = rng.uniform(-16,W), rng.uniform(496, H+4)
        c.drawLine(x+6*sin(t+y), y, x+rng.uniform(6,105), y-.5,
                   _paint(INK, rng.uniform(9, 26), rng.uniform(.2, .87)))
    for _ in range(119):
        y = rng.uniform(504, 699)
        x = 841+rng.gauss(0, .21*(y-480)+8) + 9*sin(y+.68*t)
        r = rng.uniform(4, 39)*(.6+.31*sin(t*2+y))
        _shape(c, [(x-r,y), (x,y-rng.uniform(.5, 2.5)), (x+r,y), (x,y+.3)],
               (205,77,44), rng.uniform(37, 146)*(711-y)/205)


def _skiff(c, t):
    c.save()
    c.translate(688-18*t, 583+sin(2.7*t))
    c.rotate(.55*sin(2.45*t))
    # Painted hull, canopy and a single boatman with a long pole.
    hull = sk.Path().moveTo(-66, -10).quadTo(-16, 2, 79, -12)
    hull.quadTo(63, 3, 46, 4).lineTo(-43, 4).quadTo(-59, 1, -66, -10)
    c.drawPath(hull, _paint())
    c.drawLine(-50, -5, 53, -9, _paint(PAPER, 190, .8))
    _shape(c, [(-6,-6),(2,-20),(37,-21),(51,-8)], (84, 83, 68))
    _shape(c, [(31,-7),(37,-21),(50,-8)])
    for x in range(0, 35, 6):
        c.drawLine(x-1,-8,x+5,-20,_paint(PAPER, 165, .64))
    _shape(c, [(-42,-6),(-34,-33),(-27,-30),(-20,-4)])
    c.drawCircle(-33,-35,3.6,_paint())
    _shape(c, [(-46,-36),(-33,-42),(-23,-37)])
    c.drawLine(-29,-27,-46,-19,_paint(INK, 235, 2.4))
    c.drawLine(-69,-44,-14+6*cos(t),14,_paint(INK, 230, 1.05))
    for i in range(15):
        y = 6 + i*1.6
        x = 6*sin(y*2+t*2)
        c.drawLine(x-50+i, y, x+68-i*1.5, y, _paint(INK, 88-5*i, .86))
        c.drawLine(x-37, y, x-29+i, y, _paint(INK, 103-4*i, 1.28))
    c.drawLine(47,5,167,2,_paint(INK, 81, .91))
    c.drawLine(15,7,129,10,_paint(INK, 73, .58))
    c.restore()


class Crossing:
    """Cache stationary brush work and move each plane about its own pivot."""

    def __init__(self):
        self.paper, self.sun, self.mist = _paper(), _sun(), _haze()
        self.reflected = _reflection()
        self.background = _ridge(13, [
            (-105,290),(66,193),(198,281),(279,199),(395,262),(491,211),
            (520,228),(549,194),(566,195),(606,250),(623,243),(648,282),
            (667,264),(703,298),(748,310),(800,277),(818,299),(848,278),
            (864,301),(937,270),(979,223),(1000,253),(1057,186),(1094,212),
            (1188,127),(1250,201),(1382,153)], 469,.52,210,(70,92,96))
        self.middle = _ridge(115, [
            (-102,197),(54,136),(126,194),(149,174),(177,193),(217,124),
            (232,144),(249,100),(303,91),(337,171),(364,142),(409,299),
            (439,259),(469,247),(489,273),(500,259),(531,365),(581,346),
            (622,409),(715,410),(769,445),(855,341),(909,369),(951,334),
            (1005,289),(1040,303),(1097,242),(1138,228),(1171,266),
            (1221,179),(1247,170),(1371,250)], 492,.79,245,(39,68,72))
        self.shore = _ridge(73, [
            (748,578),(831,480),(904,461),(986,451),(1020,431),
            (1081,434),(1134,390),(1182,407),(1259,366),(1384,339)],
            523, .92, 73, (23,43,44))
        self.cliff = _ridge(85, [
            (-120,418), (65,504), (134,534), (172,579), (236,579),
            (255,622), (316,646), (408,703), (504,819)], 920, 1., 185,(5,22,23))
        self.grove, self.pine = _grove(False, self.shore), _grove(True, self.cliff)
        self.pixels = np.empty((H, W, 4), np.uint8)
        self.board = sk.Surface.MakeRasterDirect(sk.ImageInfo.Make(
            W, H, sk.kRGBA_8888_ColorType, sk.kPremul_AlphaType), self.pixels)

    def frame(self, n):
        """The returned RGBA buffer is valid until the next draw."""
        c = self.board.getCanvas()
        c.clear(sk.ColorSetARGB(255, *PAPER))
        t = n/FPS
        p = n/(FRAMES-1)

        def depth(amount, *layers):
            scale = 1+.08*amount*p
            for layer, x, y in layers:
                _print(self.pixels, layer, 709-amount*74*p+(x-709)*scale,
                       422+amount*9*p+(y-422)*scale, scale)

        _print(self.pixels, self.sun, 758 - p*18, 45 + 162*p)
        depth(.05, self.background)
        _print(self.pixels, self.mist, -250+119*p, 166)
        depth(.21, self.middle)
        _print(self.pixels, self.mist, -98-125*p, 316)
        depth(.46, (self.reflected, 780, 490))
        _lake(c, t)
        depth(.46, self.grove, self.shore)
        _flock(c, t)
        _skiff(c, t)
        depth(1., self.pine, self.cliff)
        _print(self.pixels, self.paper, 0, 0)
        return self.pixels


def build():
    """Render the public study without any local inputs, fonts or audio."""
    cv.setNumThreads(1)
    cv.ocl.setUseOpenCL(False)
    OUTPUT.mkdir(exist_ok=True)
    destination = OUTPUT / "Ink-Demo.mp4"
    tmp = destination.with_suffix(".partial.mp4")
    landscape = Crossing()
    command = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-threads", "1",
        "-filter_threads", "1", "-f", "rawvideo", "-pix_fmt", "rgba",
        "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "pipe:0",
        "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,"
        "setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv",
        "-c:v", "libx264", "-threads", "1", "-preset", "veryfast", "-crf", "15",
        "-movflags", "+faststart", "-metadata", "title=Evening Crossing", str(tmp),
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        for n in range(FRAMES):
            encoder.stdin.write(landscape.frame(n))
    if encoder.returncode:
        raise subprocess.CalledProcessError(encoder.returncode, command)
    tmp.replace(destination)
    print(destination)
    return destination
