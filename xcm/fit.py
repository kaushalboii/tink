"""Extract families of lightness and pigment contours, not pixel samples."""
from pathlib import Path

import cv2 as cv
import numpy as np
from .paths import Plate, store
from .timeline import ROOT, W, H, read_index, init_cpu, digest, Meter, space, save

# More levels in the light washes. The neutral point of the two pigments is 128.
LIGHT = (255, 251, 246, 240, *range(234, 9, -7), 6, 2, 0)
CHROMA = (0, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66, 78, 92, 108, 127)
DRAWINGS = ROOT / "drawings"


def polygonize(field, channel, tones, epsilon, minimum):
    """Approximate nested iso-bands and position their boundaries between samples."""
    scale = W / field.shape[1]
    pad = cv.copyMakeBorder(field, 1, 1, 1, 1, cv.BORDER_REPLICATE)
    mn, mx = cv.minMaxLoc(field)[:2]
    for prev, tone in zip(tones, tones[1:]):
        t = (prev + tone) * .5
        lower = tone < prev
        if (lower and t < mn) or (not lower and t > mx):
            break
        _, layer = cv.threshold(field, int(t), 255, cv.THRESH_BINARY_INV if lower else cv.THRESH_BINARY)
        rings = cv.findContours(layer, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE)[0]
        contours = [cv.approxPolyDP(r, epsilon, True).reshape(-1, 2)
                    for r in rings if len(r) >= 3 and cv.contourArea(r) > minimum]
        contours = [r for r in contours if len(r) >= 3]
        if not contours:
            continue
        sizes = np.fromiter(map(len, contours), np.int32)
        xy = np.concatenate(contours)
        x, y = xy.T + 1
        # Project vertices along the local gradient, preserving long silhouette edges.
        f = pad[y, x].astype(np.float32)
        gx = pad[y, x+1].astype(np.float32) - pad[y, x-1]
        gy = pad[y+1, x].astype(np.float32) - pad[y-1, x]
        norm = np.maximum(1., np.sqrt(gx*gx + gy*gy))
        dist = np.clip(2*(t-f)/norm, -1., 1.)
        # Fillers cover both end points of a scanline. Inset by half a subpixel.
        dist -= (.21 / scale) * (1 if lower else -1)
        p = (xy.astype(np.float32) + .5 + np.stack((gx, gy), 1)*(dist/norm)[:, None])*scale
        borders = (xy == 0) | (xy == (field.shape[1]-1,field.shape[0]-1))
        p[borders] = np.where(xy[borders] == 0, -.5, (xy[borders]+1)*scale+.5)
        yield Plate(channel, tone, sizes, np.rint(16*p).astype(np.int16))


def erase_letters(rgb, n):
    from .lettering import mask
    if n >= 773:
        # Under the title descender, keep the surrounding ink blooms intact.
        region = rgb[416:570, 340:940]
        # Paper is light and low contrast here. Interpolate its two margins.
        y = np.linspace(0, 1, 120, dtype=np.float32)[:,None,None]
        upper = cv.GaussianBlur(region[8:13], (39,5), 8).mean(0)
        lower = cv.GaussianBlur(region[133:138], (39,5), 8).mean(0)
        wash = (1-y)*np.maximum(upper,235) + y*lower
        region[13:133, 29:552] = wash[:,29:552]
        region[5:18, 155:400] = np.maximum(region[5:18, 155:400], 246)
    elif n < 760:
        band = np.s_[575:702, 190:1090]
        m = mask(n)[band]
        if cv.countNonZero(m):
            rgb[band] = cv.inpaint(rgb[band], m, 4, cv.INPAINT_NS)
    return rgb


def fit(rgb, n):
    y, cr, cb = cv.split(cv.cvtColor(rgb, cv.COLOR_RGB2YCrCb))
    y = cv.GaussianBlur(y, (3,3), .55)
    detailed = 92 <= n < 195 or 304 <= n < 585 or 634 <= n
    yield from polygonize(y, 0, LIGHT, .60 if detailed else .76, 1.45 if detailed else 2.35)
    for c, field in enumerate((cr, cb), 1):
        small = cv.resize(field, (W//2, H//2), interpolation=cv.INTER_AREA)
        small = cv.GaussianBlur(small, (3,3), .68)
        for sign in (-1,1):
            yield from polygonize(small, c, tuple(128 + sign*v for v in CHROMA), .86, 3.5)


def frame_path(n):
    return DRAWINGS/f"{n:04d}.ink"


def prepare(selection=None, resume=False):
    import av
    init_cpu()
    DRAWINGS.mkdir(parents=True, exist_ok=True)
    data = read_index()
    reference = Path(data["source"])
    if digest(reference) != data["sha256"]:
        raise RuntimeError("Reference changed. Run analyze before preparing this edition.")
    meter = Meter("fit")
    wanted = set(selection if selection is not None else range(len(data["frames"])))
    if resume:
        wanted = {i for i in wanted if not frame_path(i).exists()}
    if not wanted:
        return
    count = 0
    with av.open(str(reference)) as file:
        file.streams.video[0].codec_context.thread_count = 2
        for n, frame in enumerate(file.decode(video=0)):
            if n not in wanted:
                continue
            if count % 30 == 0:
                space()
            rgb = frame.to_ndarray(format="rgb24")
            plates = list(fit(erase_letters(rgb, n), n))
            store(frame_path(n), plates)
            count += 1
            if count % 20 == 0 or count == len(wanted):
                meter.log(count, len(wanted))
            if count == len(wanted):
                break
    if count != len(wanted):
        raise RuntimeError("Incomplete source or selection")

