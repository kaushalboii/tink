"""Command-line interface for Tink: Aintinai (ஐந்திணை)."""
import argparse
from importlib.metadata import version
import shutil
import subprocess

from tink.timeline import DOCS_MEDIA, FPS, OUTPUT, UNITS


def doctor():
    import psutil
    from tink.engine import canvas as sk

    for pkg in ("numpy", "scipy", "av", "opencv-python-headless", "pillow", "psutil", "PySide6-Essentials"):
        print(f"{pkg}: {version(pkg)}")
    for binary in ("ffmpeg", "ffprobe"):
        print(subprocess.check_output([binary, "-version"], text=True).splitlines()[0])
    enc = subprocess.check_output(["ffmpeg", "-hide_banner", "-encoders"], text=True)
    for codec in ("libx264", "ffv1", "aac"):
        if codec not in enc:
            raise RuntimeError(f"Missing FFmpeg encoder: {codec}")
    print(f"Tamil font selected: {sk.pick_tamil_font()}")
    print(f"Latin font selected: {sk.pick_latin_font()}")
    print(f"Free RAM: {psutil.virtual_memory().available / (1 << 30):.2f} GiB")
    print(f"Free disk: {shutil.disk_usage('.').free / (1 << 30):.2f} GiB")


def main():
    parser = argparse.ArgumentParser(prog="tink", description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for name in ("doctor", "list", "audio", "captions", "stills", "export", "verify"):
        sub.add_parser(name)
    for name in ("render", "build"):
        cmd = sub.add_parser(name)
        cmd.add_argument("--resume", action="store_true")
        if name == "render":
            g = cmd.add_mutually_exclusive_group()
            g.add_argument("--shot", choices=tuple(UNITS))
            g.add_argument("--all", action="store_true")
            cmd.add_argument("--quality", choices=("preview", "final"), default="final")
    args = parser.parse_args()

    if args.action == "doctor":
        doctor()
    elif args.action == "list":
        for k, u in UNITS.items():
            print(f"{k}  {u.start / FPS:5.1f}s–{u.end / FPS:5.1f}s  ({u.count:3d} f)  {u.tamil}  {u.name} — {u.subtitle}")
    elif args.action == "audio":
        from tink.music import build
        build()
    elif args.action == "captions":
        from tink.lettering import export_subtitles
        for p in export_subtitles(OUTPUT):
            print(f"Wrote {p}")
    elif args.action == "stills":
        from tink.deliver import export_stills
        export_stills(DOCS_MEDIA)
    elif args.action == "render":
        from tink.render import render
        render([args.shot] if args.shot else list(UNITS), args.quality, args.resume)
    elif args.action == "export":
        from tink.deliver import export
        export()
    elif args.action == "verify":
        from tink.deliver import verify
        verify()
    elif args.action == "build":
        from tink.deliver import export, export_stills, verify
        from tink.lettering import export_subtitles
        from tink.music import build as build_audio
        from tink.render import render
        render(list(UNITS), "final", args.resume)
        build_audio()
        export_subtitles(OUTPUT)
        export()
        export_stills(DOCS_MEDIA)
        verify()


if __name__ == "__main__":
    main()
