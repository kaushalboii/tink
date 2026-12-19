"""Stationary unbleached cotton & palm-leaf (olai chuvadi) paper texture."""
from functools import lru_cache

import cv2 as cv
import numpy as np


@lru_cache(maxsize=2)
def stock(w: int, h: int):
    rng = np.random.default_rng(70421)

    def field(dx, dy):
        rows = max(2, round(h / dy))
        cols = max(2, round(w / dx))
        small = rng.standard_normal((rows, cols), dtype=np.float32)
        return cv.resize(small, (w, h), interpolation=cv.INTER_CUBIC)

    tooth = field(2.8, 1.7)
    # Subtle horizontal palm-leaf fibres give Tamil warmth without distracting from washes.
    olai = field(95.0, 2.6)
    relief = (
        0.52 * tooth
        + 0.95 * olai
        + 2.15 * field(29.0, 31.0)
        + 1.35 * field(145.0, 120.0)
    )
    # Warm parchment micro-tint (R slightly richer than B).
    delta_r = np.rint(relief + 1.2).astype(np.int16)
    delta_g = np.rint(relief + 0.3).astype(np.int16)
    delta_b = np.rint(relief - 1.1).astype(np.int16)
    delta = np.stack((delta_r, delta_g, delta_b), axis=-1)

    sx = np.arange(w, dtype=np.float32)[None, :] + 0.34 * tooth + 0.40 * field(9.0, 8.0)
    sy = np.arange(h, dtype=np.float32)[:, None] + 0.28 * field(4.0, 3.0) + 0.42 * field(9.0, 8.0)
    xy, fraction = cv.convertMaps(sx, sy, cv.CV_16SC2)
    return xy, fraction, delta


def finish(rgb: np.ndarray, tile: int = 512) -> np.ndarray:
    h, w = rgb.shape[:2]
    xy, fraction, grain = stock(w, h)
    warped = cv.remap(rgb, xy, fraction, cv.INTER_LINEAR, borderMode=cv.BORDER_REPLICATE)
    # Capillary wet fringe under crisp ink lines, processed in bounded tiles.
    for y in range(0, h, tile):
        for x in range(0, w, tile):
            left, top = max(0, x - 4), max(0, y - 4)
            part = warped[top : y + tile + 4, left : x + tile + 4]
            haze = cv.GaussianBlur(part, (9, 9), 1.55)
            dst = rgb[y : y + tile, x : x + tile]
            dh, dw = dst.shape[:2]
            b = np.s_[y - top : y - top + dh, x - left : x - left + dw]
            cv.addWeighted(part[b], 0.85, haze[b], 0.15, 0, dst)
            tone = grain[y : y + dh, x : x + dw]
            cv.add(dst, tone, dst=dst, dtype=cv.CV_8U)
    return rgb
