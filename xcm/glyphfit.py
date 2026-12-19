"""Recover closed brush outlines from stationary white captions on moving art.

Input is the local cue list described by xcm.lettering. This works in the
project's fixed caption band and frame coordinates. No typeface is required.
Use a separate output path so the original transcription can be revised later.
"""

from __future__ import annotations

import json
from pathlib import Path
import unicodedata

import av
import numpy as np
from scipy import ndimage as ndi

from .lettering import _BOX
from .timeline import FPS, H, W


def _outlines(mask: np.ndarray) -> list[list[int]]:
    """Walk exposed cell edges with the filled side on the right.

    Use integer cell corners rather than pixel centers to retain single-pixel
    strokes. Emit outer rings before their counters and islands.
    """
    edges = {}
    for dy, dx, start, end in (
        (-1, 0, (0, 0), (1, 0)),
        (0, 1, (1, 0), (1, 1)),
        (1, 0, (1, 1), (0, 1)),
        (0, -1, (0, 1), (0, 0)),
    ):
        # Component selection has already excluded the boundary of the band.
        y, x = np.where(mask & ~np.roll(mask, (-dy, -dx), (0, 1)))
        for u, v in zip(x.tolist(), y.tolist()):
            origin = (u + start[0], v + start[1])
            edges.setdefault(origin, []).append((u + end[0], v + end[1]))
    rings = []
    while edges:
        p = first = next(iter(edges))
        points = []
        while True:
            points.append(p)
            nxt = edges[p].pop()
            if not edges[p]:
                del edges[p]
            p = nxt
            if p == first:
                break
        pts = np.array(points, dtype=np.int64)
        bends = np.roll(pts, -1, axis=0) + np.roll(pts, 1, axis=0) - 2 * pts
        pts = pts[bends.any(axis=1)]
        x, y = pts.T
        area = int(x @ np.roll(y, -1) - y @ np.roll(x, -1))
        if abs(area) > 5:
            rings.append((area, pts))
    rings.sort(key=lambda ring: -abs(ring[0]))
    return [[int(area > 0), *pts.ravel().tolist()] for area, pts in rings]


def _components(floor: np.ndarray, text: str) -> np.ndarray:
    """Reject transient marks, low-contrast paper islands, and clipped artwork."""
    height, width = floor.shape
    units = sum(
        1 if unicodedata.east_asian_width(c) in ("W", "F")
        and unicodedata.category(c) not in ("Ps", "Pe") else 0.5
        for c in text
    )
    # The 66 px brush face has approximately one em of advance per full glyph.
    inset = max(1, width // 2 - round(33 * units) - 4)
    inside = np.zeros_like(floor, dtype=bool)
    inside[height // 8 + 1:height - height // 8, inset:-inset] = True
    # Thresholds are in studio-range 8-bit luma. A bright background can leave
    # enclosed slivers of paper, so tighten the cutoff if weak islands remain.
    for threshold in (168, 193, 218):
        labels, _ = ndi.label(floor > threshold, np.ones((3, 3), dtype=bool))
        area = np.bincount(labels.ravel())
        mean = np.bincount(labels.ravel(), floor.ravel()) / np.maximum(area, 1)
        keep = area >= 28
        keep[np.unique(labels[~inside])] = False
        keep[0] = False
        strong = mean >= 210
        if np.any(keep & strong) and (threshold >= 193 or np.all(strong[keep])):
            break
    return (keep & strong)[labels]


def _sample_ids(cue: dict) -> range:
    # Stay clear of fades. Keep the temporary stack bounded even for long cues.
    stop = cue["end"] - cue.get("fade_out", 0)
    start = cue["start"] + min(round(FPS * 0.6), (stop - cue["start"]) * 2 // 3)
    if start >= stop:
        raise ValueError("A caption needs at least one visible frame before fade-out")
    return range(start, stop, 1 + (stop - start - 1) // 96)


def fit(source: Path, cues: Path, dest: Path) -> None:
    """Write a new UTF-8 cue list with vector paths, leaving both inputs intact."""
    if dest.resolve() in (source.resolve(), cues.resolve()):
        raise ValueError("Choose an output path distinct from the inputs")
    rows = json.loads(cues.read_text(encoding="utf-8"))
    last = 0
    with av.open(str(source)) as clip:
        frames = enumerate(clip.decode(video=0))
        for i, cue in enumerate(rows, 1):
            if not last <= cue["start"] < cue["end"] or cue.get("fade_out", 0) < 0:
                raise ValueError(f"Invalid frame interval for cue {i}")
            last = cue["end"]
            samples = _sample_ids(cue)
            stack = []
            for n, frame in frames:
                if n not in samples:
                    continue
                frame = frame.reformat(width=W, height=H, format="yuv420p")
                plane = frame.planes[0]
                y = np.frombuffer(plane, dtype=np.uint8).reshape(-1, plane.line_size)
                stack.append(y[_BOX].copy())
                if n == samples[-1]:
                    break
            if len(stack) != len(samples):
                raise ValueError(f"Input ended before cue {i} could be fitted")
            # Low temporal quantile rejects highlights crossing a stationary face.
            k = len(stack) // 7
            floor = np.partition(np.stack(stack), k, axis=0)[k]
            cue["paths"] = _outlines(_components(floor, cue["zh"]))
            if not cue["paths"]:
                raise ValueError(f"No stable white brush lettering detected in cue {i}")
    dest.parent.mkdir(exist_ok=True, parents=True)
    body = ",\n".join("  " + json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in rows)
    dest.write_text("[\n" + body + "\n]\n", encoding="utf-8")
