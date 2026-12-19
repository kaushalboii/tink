"""U13. A hand-lettered title with dry bristle trails and spreading sumi drops."""

from functools import lru_cache
from math import cos, sin, pi
from random import Random

import cv2 as cv
import numpy as np
from xcm.engine import canvas as sk

from .roman import roman
from .titling import IMPRINTS, impression, seal

_LINEAR = None


def _smooth(t):
    t = min(1., max(0., t))
    return t*t*(3-2*t)


def _mask(alpha):
    """An alpha-only image keeps the moving layers inexpensive."""
    return sk.Image.fromarray(alpha.reshape(*alpha.shape, 1), colorType=sk.kAlpha_8_ColorType,
                              alphaType=sk.kPremul_AlphaType)


def _noise(rng, shape, dx, dy):
    h, w = shape
    knots = rng.standard_normal((h//dy + 2, w//dx + 2), dtype="f")
    return cv.resize(knots, (w, h), interpolation=cv.INTER_CUBIC)


@lru_cache(maxsize=4)
def _bloom(seed):
    """Anisotropic lobes meet pools of dilute ink at the advancing wet edge."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[-180:180, -180:180].astype("f")
    radius = np.hypot(x, y)
    angle = np.arctan2(y, x)
    field = np.full_like(radius, 95.)
    for f, a in ((4, 10), (7, 8), (13, 5), (23, 6), (51, 4), (87, 3)):
        field += a * np.sin(f*angle + rng.uniform(-pi, pi))
    field += 6*_noise(rng, x.shape, 11, 12) + 2*_noise(rng, x.shape, 3, 3)
    r = radius / field
    pool = np.clip(1.35-r, 0, .8)
    pool += .15*np.exp(-((r-.8)*10)**2)
    pool += .18*_noise(rng, x.shape, 28, 23)
    pool *= np.clip((1.73-r)*2, 0, 1)
    return _mask(cv.GaussianBlur(np.clip(pool*247, 0, 255).astype("uint8"), (17, 17), 3.1))


def _print(c, image, x, y, w, h, angle, strength):
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    c.scale(w/image.width(), h/image.height())
    c.drawImage(image, -image.width()/2, -image.height()/2, _LINEAR,
                sk.Paint(AntiAlias=True, Color=sk.ColorBLACK, Alphaf=strength))
    c.restore()


def _seal(c, alpha):
    def ink(value):
        return sk.Paint(Color=sk.ColorSetARGB(round(255*alpha), value, value, value),
                        AntiAlias=True)
    c.save()
    c.translate(616, 83)
    c.rotate(-5)
    rng = Random(67)
    rim = ink(255)
    rim.setStyle(sk.Paint.kStroke_Style)
    rim.setStrokeWidth(.83)
    for i, (x, y, r) in enumerate(((-31,-39,8.3), (0,-53,10.3), (31,-40,8.4))):
        c.drawCircle(x, y, r, ink(22))
        c.drawArc(sk.Rect.MakeLTRB(x-r+1, y-r+1, x+r-1, y+r-1), i*87, 281, False, rim)
    outline = []
    for j in range(132):
        a = j*2*pi/132
        r = 37 + rng.uniform(-.77,.77)
        outline.append((r*cos(a),r*sin(a)))
    c.drawPath(sk.Path().addPoly(outline, True), ink(20))
    for a, sweep in ((9,132), (154,27), (185,68), (259,85)):
        c.drawArc(sk.Rect.MakeLTRB(-35,-35,35,35), a,sweep, False, rim)
    c.drawArc(sk.Rect.MakeLTRB(-33,-33,33,33), 80,61, False, rim)
    c.drawArc(sk.Rect.MakeLTRB(-33,-33,33,33), 195,71, False, rim)
    seal(c, ink(255))
    c.restore()


def card(c, frame):
    """A wet title rises from the white-out and settles into the paper."""
    c.clear(sk.ColorWHITE)
    if frame == 0:
        return
    t = frame / 101
    for i, (x, y, d, strength) in enumerate((
        (107, -9, 378, .23), (84, 534, 230, .14), (398, 578, 324, .26),
        (962, 432, 219, .37), (1063, 121, 156, .12), (1202, 472, 288, .15),
        (186, 349, 78, .34), (223, 295, 26, .37), (1174, 58, 56, .24),
    )):
        growth = (.35 + .55*_smooth((frame-i)/36) + .24*t)
        _print(c, _bloom(i % 4), x, y, d*growth, d*growth, 77*i, strength*_smooth(frame/26))
    _seal(c, _smooth((frame-3)/9))
    for i, (left, top, w, h, _) in enumerate(IMPRINTS):
        a = _smooth((frame - 2*i)/9)
        body, release = impression(i)
        if release is not None:
            _print(c, release, left+w/2, top+h/2, w, h, 0, _smooth((frame-8)/10))
        _print(c, body, left+w/2, top+h/2, w, h, 0, a)
    for string, y, size, tracking, onset in (
        ("BOONIE BEARS: THE HIDDEN PROTECTOR", 316, 13.6, 1.5, 6),
        ("UNOFFICIAL AI ANIMATION STUDY", 383, 15.8, 2.45, 8),
        ("Original film and characters © Fantawild Animation", 415, 12.5, .94, 8),
    ):
        color = sk.ColorSetARGB(round(239*_smooth((frame-onset)/12)), 20, 20, 21)
        roman(c, string, 640, y, size, color, tracking)
