"""Letter the wide picture in scene coordinates, without consulting a font manager."""

from functools import lru_cache
import cv2 as cv
import numpy as np
from xcm.engine import canvas as sk

from .brush import chinese
from .dialogue import CUES, export
from .roman import roman

__all__ = ["CUES", "caption", "title", "export"]


@lru_cache(maxsize=3)
def _typeset(index):
    _, _, zh, en = CUES[index]
    # Resolve at twice the final size, then downsample for the fine serif details.
    w, h = 1856, 236
    surf = sk.Surface(2*w, 2*h)
    c = surf.getCanvas()
    c.clear(sk.ColorTRANSPARENT)
    c.translate(w, 0)
    c.scale(4, 4)
    c.save()
    c.translate(0, 39)
    c.drawPath(chinese(zh, 49), sk.Paint(Color=sk.ColorWHITE, AntiAlias=True))
    c.restore()
    roman(c, en, 0, 83, 16, sk.ColorWHITE)
    a = surf.toarray(colorType=sk.kRGBA_8888_ColorType)[:, :, 3]
    a = cv.resize(a, (w, h), interpolation=cv.INTER_AREA)
    _, x = np.nonzero(a)
    left, right = x.min() - 17, x.max() + 18
    assert left >= 0 and right <= w
    a = a[:, left:right].copy()
    # Tight keyline inside a broad, low charcoal shadow. Never blur the text itself.
    edge = cv.dilate(a, cv.getStructuringElement(cv.MORPH_ELLIPSE, (5, 5)))
    shade = cv.GaussianBlur(edge, (25, 25), 4)
    dark = np.maximum(cv.GaussianBlur(edge, (5, 5), 1.05) * .70, np.roll(shade, 3, 0))
    alpha = a + (1 - a / 255) * dark
    image = sk.Image.fromarray(cv.merge([a, a, a, np.rint(alpha).astype("uint8")]),
                               colorType=sk.kRGBA_8888_ColorType, alphaType=sk.kPremul_AlphaType)
    return image, float(left - w // 2)


def caption(c, n):
    """Paint a bilingual cue at its source frame number, including the fades."""
    for index, (start, end, _, _) in enumerate(CUES):
        if start <= n < end:
            amount = min(1., (n - start + 1) / 3, (end - n) / 2)
            image, dx = _typeset(index)
            c.save()
            c.translate(640, 430 if 2109 <= n < 2117 else 420)
            c.scale(.5, .5)
            c.drawImage(image, dx, 0, None,
                        sk.Paint(Alphaf=amount))
            c.restore()
            return


def title(c, n):
    """Draw the end card in source clock frames 3340 through 3441."""
    from .card import card
    card(c, n - 3340)
