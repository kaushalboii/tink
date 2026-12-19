"""Assemble verified V2 reels and validate the released files without a reference."""
import json
from fractions import Fraction
import subprocess as sp
import wave

import av

from xcm.deliver import COLOR
from xcm.quality import _levels
from xcm.timeline import digest, save, space
from .timeline import BASENAME, OUTPUT, FPS, RATE, LENGTH, SAMPLES, W, H, LOCAL, UNITS
from .render import FOLDER, reel, verified, signature

MOVIE = OUTPUT / (BASENAME + ".mp4")
MASTER = OUTPUT / (BASENAME + "-Master.mkv")
WAV = OUTPUT / (BASENAME + "-Soundtrack.wav")
SIDECARS = [OUTPUT / (BASENAME + ext) for ext in (".zh.srt", ".en.srt", ".ass")]
META = ["-metadata","title=XCM Ink V2 | Boonie Bears: The Hidden Protector | Unofficial study",
        "-metadata","comment=Independent animation study. Original film and characters © Fantawild Animation. "
        "No affiliation or endorsement. Instrumental sound synthesized in code."]


def _check_sound():
    with wave.open(str(WAV),"rb") as audio:
        values = audio.getparams()[:4]
        if values != (2,3,RATE,SAMPLES):
            raise ValueError(f"Incorrect PCM timebase or sample count: {values}")


def _encode(path,args):
    tmp = path.with_suffix(".part"+path.suffix)
    sp.run(["ffmpeg","-v","error","-nostdin","-y","-filter_threads","1",
            *args,*META,str(tmp)],check=True)
    tmp.replace(path)


def export():
    space()
    _check_sound()
    lines = ["ffconcat version 1.0"]
    for name,unit in UNITS.items():
        path = reel(name)
        if not verified(path, signature(unit,"final")):
            raise ValueError(f"Stale or incomplete {name}. Run xcm v2 render --all --resume")
        lines.extend((f"file {path.name}", f"duration {unit.count/FPS:.9f}"))
    manifest = FOLDER / "v2.ffconcat"
    manifest.write_text("\n".join(lines)+"\n",encoding="ascii")
    print("Muxing verified RGB reels and stereo PCM",flush=True)
    _encode(MASTER,["-f","concat","-safe","1","-i",str(manifest),"-i",str(WAV),
                    "-map","0:v","-map","1:a","-c","copy"])
    print("Encoding widescreen BT.709 H.264 and stereo AAC",flush=True)
    _encode(MOVIE,["-threads","2","-i",str(MASTER),
                   "-vf",f"setpts=N/({FPS}*TB),"+COLOR,
                   "-c:v","libx264","-threads","2","-preset","medium","-crf","13",
                   "-x264-params","rc-lookahead=16","-r",str(FPS),"-color_primaries","bt709",
                   "-color_trc","bt709","-colorspace","bt709","-c:a","aac","-b:a","320k",
                   "-movflags","+faststart"])
    print(MOVIE,flush=True)


def _audio_hash(path):
    return sp.check_output(["ffmpeg","-v","error","-nostdin","-i",str(path),"-map","0:a",
                            "-c:a","pcm_s24le","-f","hash","-hash","sha256","-"],text=True).strip()


def _inspect(path):
    master = path == MASTER
    meta = json.loads(sp.check_output(["ffprobe","-v","error","-of","json",
                                       "-show_streams","-show_format",str(path)]))
    video,audio = (next(s for s in meta["streams"] if s["codec_type"]==kind)
                   for kind in ("video","audio"))
    if (video["width"],video["height"],Fraction(video["avg_frame_rate"]),video["codec_name"]) != (
            W,H,FPS,"ffv1" if master else "h264"):
        raise ValueError(f"Unexpected video stream in {path}")
    if (audio["channels"],int(audio["sample_rate"]),audio["codec_name"]) != (
            2,RATE,"pcm_s24le" if master else "aac"):
        raise ValueError(f"Unexpected audio in {path}")
    if abs(float(audio.get("start_time",0)))>.002 or abs(float(meta["format"]["duration"])-LENGTH/FPS)>.002:
        raise ValueError(f"Incorrect duration or audio start in {path}")
    if not master:
        if video["pix_fmt"]!="yuv420p" or any(video[k]!="bt709" for k in
                ("color_primaries","color_space","color_transfer")):
            raise ValueError("Incorrect BT.709 delivery transform")
        if abs(float(audio["duration"])-LENGTH/FPS)>.002:
            raise ValueError("AAC duration differs by more than 2 ms")
    count = 0
    with av.open(str(path)) as container:
        v = container.streams.video[0]
        v.codec_context.thread_count = 2
        # FFV1 encodes one packet per frame. The playback file is fully decoded here.
        frames = container.demux(v) if master else container.decode(v)
        for frame in frames:
            if master and not frame.size:
                continue
            if frame.pts is None or abs(float(frame.pts*frame.time_base)-count/FPS)>.002:
                raise ValueError(f"Bad presentation time for frame {count} in {path}")
            count += 1
    if count != LENGTH:
        raise ValueError(f"Found {count} frames in {path}")
    return dict(frames=count,seconds=LENGTH/FPS,video=video["codec_name"],audio=audio["codec_name"])


def verify():
    from .lettering import CUES
    _check_sound()
    results = {}
    for path in (MASTER, MOVIE):
        print("Inspecting",path,flush=True)
        results[path.name] = _inspect(path)
    pcm = _audio_hash(WAV)
    if _audio_hash(MASTER)!=pcm:
        raise ValueError("Master audio differs from the generated soundtrack")
    for path in (WAV, MOVIE):
        loudness,peak = _levels(path)
        if not -80 < loudness < 0 or not -80 < peak <= -1:
            raise ValueError(f"Check the mix of {path}: {loudness} LUFS / {peak} dBTP")
        results.setdefault(path.name,{}).update(lufs=loudness,dbtp=peak)
    for p in SIDECARS:
        text = p.read_text(encoding="utf8")
        ass = p.suffix==".ass"
        if text.count("Dialogue: " if ass else " --> ") != len(CUES)*(2 if ass else 1):
            raise ValueError(f"Missing cues in {p}")
    results["pcm"] = pcm
    results["samples_per_channel"] = SAMPLES
    results["sha256"] = {f.name: digest(f) for f in (MOVIE,MASTER,WAV,*SIDECARS)}
    save(LOCAL/"verification.json",results)
    print(json.dumps(results,indent=2))
    return results
