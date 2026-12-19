"""Deterministic drawing, bounded memory and content-addressed reel recovery."""
from functools import lru_cache
from importlib import import_module
from pathlib import Path
import hashlib
import json
import subprocess as sp

import cv2 as cv
import numpy as np
from xcm.engine import canvas as sk

from xcm.engine.paper import finish
from xcm.timeline import Meter, digest, init_cpu, save, space
from .timeline import W, H, FPS, LOCAL, UNITS, STUDIES, unit_at

FOLDER = LOCAL / "reels"
HERE = Path(__file__).resolve().parent


@lru_cache(maxsize=1)
def encoder_id():
    return sp.check_output(["ffmpeg","-version"]).splitlines()[0]


def signature(unit, quality):
    """Include drawing sources, engine, lettering, runtime, edit and sampling mode."""
    files = [Path(__file__), HERE/"timeline.py", *HERE.parent.joinpath("engine").rglob("*.py"),
             *HERE.joinpath("lettering").rglob("*.py")]
    if unit.module != "lettering":
        files.append(HERE/"shots"/(unit.module+".py"))
        if unit.module in ("village", "power", "origins", "festival", "lotus"):
            files.extend(HERE.joinpath("characters").rglob("*.py"))
        shared = {"origins": ("reed", "battle", "sha", "current", "river"), "lotus": ("reed",),
                  "power": ("reed", "daybreak", "pursuit"), "festival": ("reed",)}
        files.extend(HERE/"shots"/(f+".py") for f in shared.get(unit.module, ()))
    key = hashlib.sha256(encoder_id())
    key.update(repr((quality,unit.start,unit.end,sk.__version__,np.__version__,cv.__version__)).encode())
    for f in sorted(files):
        key.update(f.relative_to(HERE.parent).as_posix().encode())
        key.update(f.read_bytes().replace(b"\r\n", b"\n"))
    return key.hexdigest()


class Stage:
    """Native N32 surface. Each numbered exposure can be drawn from a cold start."""
    def __init__(self, final=True):
        self.final = final
        self.size = (W,H) if final else (W//2,H//2)
        scale = 4 if final else 1
        self.board = sk.Surface(1280*scale,540*scale)
        self.pixels = self.board.pixels()
        self.canvas = self.board.getCanvas()
        self.canvas.scale(scale,scale)

    def frame(self,n,subtitles=True):
        unit = UNITS[unit_at(n)]
        c = self.canvas
        c.clear(0xfffffdfd)
        old = c.save()
        try:
            if unit.module == "lettering":
                from .lettering import title
                title(c,n)
            else:
                scene = import_module(f".shots.{unit.module}",__package__)
                scene.draw(c,n)
        finally:
            c.restoreToCount(old)
        if subtitles and unit.module != "lettering":
            from .lettering import caption
            old = c.save()
            try:
                caption(c,n)
            finally:
                c.restoreToCount(old)
        dst = cv.resize(self.pixels,self.size,interpolation=cv.INTER_AREA) if self.final else self.pixels
        return finish(cv.cvtColor(dst,cv.COLOR_BGRA2RGB))


def reel(name,quality="final"):
    return FOLDER/(name+(".mkv" if quality=="final" else ".mp4"))


def verified(path, inputs):
    try:
        state = json.loads(path.with_suffix(path.suffix+".json").read_text(encoding="utf8"))
        return state.get("inputs")==inputs and state.get("checksum")==digest(path)
    except (OSError,ValueError,AttributeError):
        return False


def render(names,quality="final",resume=True):
    init_cpu()
    FOLDER.mkdir(parents=True,exist_ok=True)
    final = quality=="final"
    stage = None
    for name in names:
        if name in STUDIES:
            start,end = STUDIES[name]
            inputs = str((start,end)) + "".join(signature(u,quality) for u in UNITS.values()
                                                  if u.start<end and u.end>start)
        else:
            unit = UNITS[name]
            start,end = unit.start,unit.end
            inputs = signature(unit,quality)
        path = reel(name,quality)
        if resume and verified(path,inputs):
            print("Verified",path,flush=True)
            continue
        space()
        stage = stage or Stage(final)
        tmp = path.with_suffix(".part"+path.suffix)
        width,height = stage.size
        codec = (["-c:v","ffv1","-level","3","-slicecrc","1","-pix_fmt","bgr0"] if final else
                 ["-c:v","libx264","-crf","16","-preset","veryfast","-pix_fmt","yuv420p"])
        cmd = ["ffmpeg","-y","-v","error","-filter_threads","1","-f","rawvideo","-pix_fmt","rgb24",
               "-s",f"{width}x{height}","-framerate",str(FPS),"-i","pipe:0","-an",*codec,
               "-threads","2",str(tmp)]
        meter = Meter(name)
        with sp.Popen(cmd,stdin=sp.PIPE) as process:
            try:
                for n in range(start,end):
                    process.stdin.write(memoryview(stage.frame(n)))
                    if (n+1-start)%30 == 0:
                        space()
                        meter.log(n+1-start,end-start)
            finally:
                process.stdin.close()
            if process.wait():
                raise RuntimeError(f"Encoder failed for {name}")
        tmp.replace(path)
        save(path.with_suffix(path.suffix+".json"),
             dict(start=start,end=end,inputs=inputs,checksum=digest(path)))
        meter.log(end-start,end-start)
