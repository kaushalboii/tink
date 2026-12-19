"""Concatenate verified reels, mux synthesized PCM, emit web MP4 & gallery stills."""
from fractions import Fraction
import json
import subprocess as sp
import wave

import av
import cv2 as cv

from tink.lettering import CUES
from tink.render import FOLDER, Stage, reel_path, signature, verified
from tink.timeline import (BASENAME, DOCS_MEDIA, FPS, H, LENGTH, LOCAL, OUTPUT,
                           RATE, SAMPLES, UNITS, W, check_disk, digest, save_json)

MASTER = OUTPUT / f"{BASENAME}-Master.mkv"
MOVIE = OUTPUT / f"{BASENAME}.mp4"
WAV = OUTPUT / f"{BASENAME}-Soundtrack.wav"
META = [
    "-metadata", "title=Tink: Aintinai (ஐந்திணை) | The Five Sangam Landscapes",
    "-metadata", "comment=Procedural ink-wash short film & synthesized Carnatic/Sangam score in Python.",
]


def _check_sound() -> None:
    with wave.open(str(WAV), "rb") as audio:
        params = audio.getparams()[:4]
        if params != (2, 3, RATE, SAMPLES):
            raise ValueError(f"Unexpected WAV params: {params}, expected {(2, 3, RATE, SAMPLES)}")


def _encode(path, args) -> None:
    tmp = path.with_suffix(".part" + path.suffix)
    sp.run(["ffmpeg", "-v", "error", "-nostdin", "-y", *args, *META, str(tmp)], check=True)
    tmp.replace(path)


def export():
    check_disk(0.6)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    _check_sound()
    lines = ["ffconcat version 1.0"]
    for name, unit in UNITS.items():
        path = reel_path(name, "final")
        if not verified(path, signature(unit, "final")):
            raise ValueError(f"Stale or incomplete {name}. Run `uv run tink render --all --resume`")
        lines.extend((f"file {path.name}", f"duration {unit.count / FPS:.9f}"))
    manifest = FOLDER / "v1.ffconcat"
    manifest.write_text("\n".join(lines) + "\n", encoding="ascii")

    print("Muxing verified FFV1 reels & 24-bit PCM master...", flush=True)
    _encode(MASTER, [
        "-f", "concat", "-safe", "1", "-i", str(manifest),
        "-i", str(WAV), "-map", "0:v", "-map", "1:a", "-c", "copy",
    ])

    print("Encoding web-ready BT.709 H.264/AAC MP4...", flush=True)
    _encode(MOVIE, [
        "-i", str(MASTER),
        "-vf", f"setpts=N/({FPS}*TB),scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-r", str(FPS),
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
    ])
    print(f"Wrote {MOVIE} ({MOVIE.stat().st_size / (1 << 20):.2f} MiB)", flush=True)


def export_stills(dest: type(DOCS_MEDIA) = DOCS_MEDIA):
    """Render high-quality WebP stills for README and GitHub Pages gallery."""
    dest.mkdir(parents=True, exist_ok=True)
    stage = Stage(final=False)
    for name, unit in UNITS.items():
        rgb = stage.frame(unit.poster_frame, subtitles=False)
        bgr = cv.cvtColor(rgb, cv.COLOR_RGB2BGR)
        out = dest / f"{unit.module}.webp"
        cv.imwrite(str(out), bgr, [cv.IMWRITE_WEBP_QUALITY, 86])
        print(f"Still {name} ({unit.module}) -> {out}", flush=True)


def _inspect(path):
    master = path == MASTER
    meta = json.loads(sp.check_output([
        "ffprobe", "-v", "error", "-of", "json", "-show_streams", "-show_format", str(path),
    ]))
    video = next(s for s in meta["streams"] if s["codec_type"] == "video")
    audio = next(s for s in meta["streams"] if s["codec_type"] == "audio")
    if (video["width"], video["height"], Fraction(video["avg_frame_rate"]), video["codec_name"]) != (
        W, H, FPS, "ffv1" if master else "h264"
    ):
        raise ValueError(f"Unexpected video stream in {path}: {video}")
    if (audio["channels"], int(audio["sample_rate"]), audio["codec_name"]) != (
        2, RATE, "pcm_s24le" if master else "aac"
    ):
        raise ValueError(f"Unexpected audio stream in {path}: {audio}")
    dur = float(meta["format"]["duration"])
    if abs(dur - LENGTH / FPS) > 0.05:
        raise ValueError(f"Duration mismatch in {path}: {dur:.3f}s vs {LENGTH / FPS:.3f}s")
    count = 0
    with av.open(str(path)) as container:
        v = container.streams.video[0]
        seq = container.demux(v) if master else container.decode(v)
        for frame in seq:
            if master and not frame.size:
                continue
            count += 1
    if count != LENGTH:
        raise ValueError(f"Expected {LENGTH} frames in {path}, got {count}")
    return dict(frames=count, seconds=round(dur, 3), video=video["codec_name"],
                audio=audio["codec_name"], size_mib=round(path.stat().st_size / (1 << 20), 2))


def verify():
    _check_sound()
    results = {}
    for p in (MASTER, MOVIE):
        results[p.name] = _inspect(p)
    for lang in ("ta", "en"):
        srt = OUTPUT / f"{BASENAME}.{lang}.srt"
        if srt.read_text(encoding="utf8").count(" --> ") != len(CUES):
            raise ValueError(f"Cue count mismatch in {srt}")
    results["sha256"] = {
        MOVIE.name: digest(MOVIE),
        WAV.name: digest(WAV),
    }
    save_json(LOCAL / "verification.json", results)
    print(json.dumps(results, indent=2), flush=True)
    return results
