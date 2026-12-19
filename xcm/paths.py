"""An editable stack of ink-density isolines, in drawing coordinates.

One plate = even/odd filled compound paths of a single tone. Vertices are
signed 1/16 units. Only geometry, paint values and contour lengths are stored.
"""
import io
import zlib
from dataclasses import dataclass
from pathlib import Path
import numpy as np


@dataclass
class Plate:
    channel: int
    tone: int
    sizes: np.ndarray
    points: np.ndarray

    def rings(self):
        at = 0
        for size in self.sizes:
            yield self.points[at:at + size]
            at += size


def store(target: Path, plates: list[Plate]):
    data = io.BytesIO()
    header = [(p.channel, p.tone, len(p.sizes)) for p in plates]
    np.save(data, np.array(header, dtype="<i4").reshape(-1, 3), allow_pickle=False)
    if plates:
        np.save(data, np.concatenate([p.sizes for p in plates]).astype("<i4"), allow_pickle=False)
        points = np.concatenate([p.points for p in plates])
        np.save(data, np.diff(points, axis=0, prepend=np.zeros((1, 2), np.int16)).astype("<i2"), allow_pickle=False)
    tmp = target.with_suffix(".partial")
    tmp.write_bytes(zlib.compress(data.getvalue(), 1))
    tmp.replace(target)


def load(target: Path):
    data = io.BytesIO(zlib.decompress(target.read_bytes()))
    header = np.load(data, allow_pickle=False)
    if not len(header):
        return []
    sizes = np.load(data, allow_pickle=False)
    points = np.load(data, allow_pickle=False).cumsum(axis=0, dtype=np.int32)
    plates, j, k = [], 0, 0
    for ch, tone, count in header:
        rings = sizes[j:j+count]
        length = int(rings.sum())
        plates.append(Plate(int(ch), int(tone), rings, points[k:k+length]))
        k += length
        j += count
    if j != len(sizes) or k != len(points):
        raise ValueError("Incomplete compound path")
    return plates
