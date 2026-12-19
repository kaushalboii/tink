"""Assemble complete, verified reels and mux a programmatic stereo score."""
import json
from pathlib import Path
import subprocess as sp

from .timeline import UNITS, FPS, OUTPUT, digest, space
from .render import FOLDER, signature

META = ["-metadata", "title=XCM Ink | Unofficial AI Animation Study",
        "-metadata", "comment=Independent code study. Original film and characters © Fantawild Animation. No affiliation or endorsement."]
COLOR = ("scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=lanczos+accurate_rnd,"
         "format=yuv420p,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv")


def encode(target, args):
    tmp = target.with_name(target.stem + ".part" + target.suffix)
    sp.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-filter_threads", "1",
            *args, *META, str(tmp)], check=True)
    tmp.replace(target)


def export():
    from .lettering import build
    space()
    build()
    score = OUTPUT/"XCM-Ink-Soundtrack.wav"
    if not score.is_file():
        raise FileNotFoundError("Run xcm audio before export.")
    manifest = FOLDER / "reels.ffconcat"
    spec = ["ffconcat version 1.0"]
    for name,(start,end) in UNITS.items():
        reel = FOLDER / (name+".mkv")
        metadata = json.loads(reel.with_suffix(".mkv.json").read_text())
        if metadata["checksum"] != digest(reel) or metadata["inputs"] != signature(start,end,"final"):
            raise RuntimeError(f"Inputs changed in {name}. Run xcm render --all --resume.")
        spec += [f"file {reel.name}", f"duration {(end-start)/FPS:.9f}"]
    manifest.write_text("\n".join(spec)+"\n",encoding="ascii")
    master = OUTPUT/"XCM-Ink-Master.mkv"
    print("Muxing RGB FFV1 and PCM", flush=True)
    encode(master, ["-f","concat","-safe","1","-i",str(manifest),"-i",str(score),
                    "-map","0:v:0","-map","1:a:0","-c","copy"])
    print("Encoding BT.709 AVC and stereo AAC", flush=True)
    encode(OUTPUT/"XCM-Ink.mp4", [
        "-threads","2","-i",str(master),"-vf",COLOR,"-c:v","libx264","-threads","2",
        "-r",str(FPS),"-preset","slow","-crf","13","-x264-params","rc-lookahead=16",
        "-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709",
        "-c:a","aac","-b:a","320k","-movflags","+faststart"])
