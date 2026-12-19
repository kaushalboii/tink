"""Deterministic CPU rendering with content-addressed FFV1 reel recovery."""
from functools import lru_cache
from importlib import import_module
from pathlib import Path
import hashlib
import json
import subprocess as sp
import time

import cv2 as cv
import numpy as np

from tink.engine import canvas as sk
from tink.engine.paper import finish
from tink.lettering import caption
from tink.timeline import (FIELD_H, FIELD_W, FPS, H, LOCAL, SUPERSAMPLE, UNITS,
                           W, check_disk, digest, save_json, unit_at)

FOLDER = LOCAL / "reels"
HERE = Path(__file__).resolve().parent


@lru_cache(maxsize=1)
def encoder_id() -> bytes:
    return sp.check_output(["ffmpeg", "-version"]).splitlines()[0]


def signature(unit, quality: str) -> str:
    files = [
        Path(__file__),
        HERE / "timeline.py",
        *HERE.joinpath("engine").rglob("*.py"),
        *HERE.joinpath("lettering").rglob("*.py"),
        HERE / "shots" / (unit.module + ".py"),
    ]
    if unit.module == "closing":
        files.append(HERE / "shots" / "opening.py")
    h = hashlib.sha256(encoder_id())
    h.update(repr((quality, unit.start, unit.end, W, H, SUPERSAMPLE, sk.__version__, np.__version__, cv.__version__)).encode())
    for f in sorted(files):
        h.update(f.relative_to(HERE.parent).as_posix().encode())
        h.update(f.read_bytes().replace(b"\r\n", b"\n"))
    return h.hexdigest()


class Stage:
    """Supersampled offscreen surface. Every frame renders deterministically from cold start."""

    def __init__(self, final: bool = True):
        self.final = final
        self.size = (W, H) if final else (FIELD_W, FIELD_H)
        scale = SUPERSAMPLE if final else 1
        self.board = sk.Surface(FIELD_W * scale, FIELD_H * scale)
        self.pixels = self.board.pixels()
        self.canvas = self.board.getCanvas()
        self.canvas.scale(scale, scale)

    def frame(self, n: int, subtitles: bool = True) -> np.ndarray:
        unit = UNITS[unit_at(n)]
        c = self.canvas
        c.clear(0xFFF7EFE0)
        old = c.save()
        try:
            scene = import_module(f".shots.{unit.module}", __package__)
            scene.draw(c, n)
        finally:
            c.restoreToCount(old)
        if subtitles and unit.module not in ("opening", "closing"):
            old = c.save()
            try:
                caption(c, n)
            finally:
                c.restoreToCount(old)
        dst = cv.resize(self.pixels, self.size, interpolation=cv.INTER_AREA) if self.final else self.pixels
        return finish(cv.cvtColor(dst, cv.COLOR_BGRA2RGB))


def reel_path(name: str, quality: str = "final") -> Path:
    return FOLDER / (name + (".mkv" if quality == "final" else ".mp4"))


def verified(path: Path, inputs: str) -> bool:
    try:
        meta = json.loads(path.with_suffix(path.suffix + ".json").read_text(encoding="utf8"))
        return meta.get("inputs") == inputs and meta.get("checksum") == digest(path)
    except (OSError, ValueError, AttributeError):
        return False


def render(names, quality: str = "final", resume: bool = True):
    FOLDER.mkdir(parents=True, exist_ok=True)
    final = quality == "final"
    stage = None
    for name in names:
        unit = UNITS[name]
        inputs = signature(unit, quality)
        path = reel_path(name, quality)
        if resume and verified(path, inputs):
            print(f"Verified {path}", flush=True)
            continue
        check_disk(0.6)
        stage = stage or Stage(final=final)
        tmp = path.with_suffix(".part" + path.suffix)
        width, height = stage.size
        codec = (
            ["-c:v", "ffv1", "-level", "3", "-slicecrc", "1", "-pix_fmt", "bgr0"]
            if final
            else ["-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p"]
        )
        cmd = [
            "ffmpeg", "-y", "-v", "error", "-filter_threads", "1",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{width}x{height}",
            "-framerate", str(FPS), "-i", "pipe:0", "-an", *codec,
            "-threads", "2", str(tmp),
        ]
        t0 = time.monotonic()
        with sp.Popen(cmd, stdin=sp.PIPE) as proc:
            try:
                for i, n in enumerate(range(unit.start, unit.end), 1):
                    proc.stdin.write(memoryview(stage.frame(n)))
                    if i % 60 == 0 or i == unit.count:
                        dt = time.monotonic() - t0
                        print(f"[{name}] {i}/{unit.count} frames ({i / max(1e-3, dt):.1f} fps)", flush=True)
            finally:
                proc.stdin.close()
            if proc.wait():
                raise RuntimeError(f"FFmpeg failed while encoding {name}")
        tmp.replace(path)
        save_json(
            path.with_suffix(path.suffix + ".json"),
            dict(start=unit.start, end=unit.end, inputs=inputs, checksum=digest(path)),
        )
