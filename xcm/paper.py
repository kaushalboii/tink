"""Repeatable paper stock, with a soft capillary fringe around dark contours."""
from functools import lru_cache
import cv2 as cv
import numpy as np
from .timeline import H, W


@lru_cache(maxsize=1)
def paper():
    rng = np.random.default_rng(9681)

    def cloud(pitch):
        patch = rng.standard_normal((H//pitch+1,W//pitch+1), dtype=np.float32)
        return cv.resize(patch, (W,H), interpolation=cv.INTER_CUBIC)

    tooth = cloud(1)
    fibres = cv.GaussianBlur(tooth, (11,3), 2.6, sigmaY=.48)
    grain = .88*tooth + 2.2*fibres + .72*cloud(3) + .59*cloud(8) + .54*cloud(23)
    return grain, .08*cloud(2)+.075*cloud(6), .08*cloud(2)+.065*cloud(6)


def diffuse(density, tile=None):
    if tile is None:
        import psutil
        tile = 256 if psutil.virtual_memory().available < 768 * 2**20 else 512
    # A guided diffusion pass. Preserve steep pen lines and dissolve
    # shallow quantization boundaries in the veils of diluted ink.
    result = np.empty_like(density)
    grain, dx, dy = paper()
    for top in range(0,H,tile):
        for left in range(0,W,tile):
            x, y = max(0,left-28), max(0,top-28)
            box = np.s_[y:top+tile+28,x:left+tile+28]
            local = density[box].astype(np.float32)
            mean = cv.blur(local,(21,21))
            spread = cv.blur(local*local,(21,21)) - mean*mean
            keep = cv.blur(spread/(spread+36.),(15,15))
            soft = cv.GaussianBlur(local, (5,5), .435)
            wash = cv.blur(mean,(13,13))
            mixed = wash + keep * (soft-wash)
            # Let the paper displace the tips by a fraction of a pixel.
            sy, sx = local.shape
            sample = cv.remap(mixed, np.arange(sx,dtype=np.float32)[None,:]+dx[box],
                              np.arange(sy,dtype=np.float32)[:,None]+dy[box], cv.INTER_LINEAR,
                              borderMode=cv.BORDER_REFLECT_101)
            edge = sample - cv.GaussianBlur(sample,(7,7),1.2)
            tint = np.clip(.20 + np.minimum(sample,255-sample)*.026,.20,1.05)
            out = sample + .31*edge + .65*grain[box]*tint
            result[top:top+tile,left:left+tile] = np.clip(
                out[top-y:top-y+tile,left-x:left-x+tile]+.5,0,255).astype(np.uint8)
    return result
