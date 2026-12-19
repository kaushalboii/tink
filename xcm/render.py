"""Render entirely from drawn paths, private cues and edit controls."""
from pathlib import Path
import hashlib
import subprocess as sp

from . import lettering, motion, paint, paper, paths
from .timeline import ROOT, UNITS, STUDIES, W, H, FPS, Meter, space, init_cpu, digest, save

FOLDER = ROOT / "reels"
INPUT = ROOT / "drawings"


def signature(start, end, quality):
    h = hashlib.sha256(quality.encode())
    sources = [Path(module.__file__) for module in (lettering, motion, paint, paper, paths)]
    sources += [Path(__file__), Path("private/cues.json")]
    if Path("private/direction.json").exists():
        sources.append(Path("private/direction.json"))
    for file in sources:
        h.update(file.read_bytes())
    for i in range(start,end):
        h.update(bytes.fromhex(digest(INPUT / f"{i:04d}.ink")))
    return h.hexdigest()


def frame(i, scale=2):
    plates = paths.load(INPUT/f"{i:04d}.ink")
    motion.pose(plates, i)
    rgb = paint.draw(plates,scale)
    motion.accents(rgb,i)
    return lettering.paint(rgb,i)


def clip(name, start, end, quality, resume):
    import json
    final = quality == "final"
    path = FOLDER / (name + (".mkv" if final else ".mp4"))
    record = path.with_suffix(path.suffix+".json")
    sha = signature(start,end,quality)
    if resume and path.is_file() and record.exists():
        known = json.loads(record.read_text())
        if known["inputs"] == sha and known["checksum"] == digest(path):
            print(f"Verified {path}", flush=True)
            return path
    meter = Meter(name)
    partial = path.with_name(name + ".part" + path.suffix)
    flags = (["-c:v","ffv1","-level","3","-slicecrc","1","-pix_fmt","bgr0"]
             if final else ["-c:v","libx264","-preset","veryfast","-crf","16","-pix_fmt","yuv420p"])
    cmd = ["ffmpeg","-v","error","-y","-filter_threads","1","-f","rawvideo","-pix_fmt","rgb24",
           "-s",f"{W}x{H}","-framerate",str(FPS),"-i","pipe:0","-an",*flags,"-threads","2",str(partial)]
    space()
    with sp.Popen(cmd,stdin=sp.PIPE) as enc:
        try:
            for n in range(start,end):
                enc.stdin.write(memoryview(frame(n,2 if final else 1)))
                if (n+1-start)%30 == 0:
                    space()
                    meter.log(n+1-start,end-start)
        finally:
            enc.stdin.close()
        if enc.wait():
            raise RuntimeError(f"Encoder failed at {name}")
    partial.replace(path)
    save(record,{"start": start, "end": end,"inputs":sha,"checksum":digest(path)})
    meter.log(end-start,end-start)
    return path


def render(names, quality="final", resume=True):
    init_cpu()
    FOLDER.mkdir(exist_ok=True, parents=True)
    units = {**UNITS, **STUDIES}
    return [clip(name, *units[name],quality,resume) for name in names]
