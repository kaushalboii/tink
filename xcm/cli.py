"""Command-line production console."""
import argparse
from importlib.metadata import version
from pathlib import Path
import shutil
import subprocess

from .timeline import UNITS, STUDIES, ROOT, read_index, save


def doctor():
    import psutil
    for pkg in ("numpy","scipy","av","opencv-python-headless","skia-python","pillow","psutil","PySide6-Essentials"):
        print(pkg, version(pkg))
    for binary in ("ffmpeg","ffprobe"):
        print(subprocess.check_output([binary, "-version"],text=True).splitlines()[0])
    enc = subprocess.check_output(["ffmpeg","-hide_banner","-encoders"],text=True)
    for codec in ("libx264","ffv1","aac"):
        if codec not in enc:
            raise RuntimeError(f"Missing encoder: {codec}")
    print(f"Free RAM {psutil.virtual_memory().available / 2**30:.2f} GiB")
    print(f"Free disk {shutil.disk_usage('.').free / 2**30:.2f} GiB")
    for file in ("private/score.json","private/cues.json","private/direction.json"):
        print(file, "available" if Path(file).is_file() else "absent (V1 only, V2 and demo are independent)")


def main():
    parser = argparse.ArgumentParser(prog="xcm",description=__doc__)
    cmd = parser.add_subparsers(dest="action",required=True)
    from .v2.cli import register
    register(cmd)
    for action in ("doctor","demo","audio","export","captions"):
        cmd.add_parser(action)
    spec = cmd.add_parser("analyze")
    spec.add_argument("--input",type=Path,required=True)
    glyph = cmd.add_parser("glyphs")
    glyph.add_argument("--cues",type=Path,required=True)
    glyph.add_argument("--dest",type=Path,default=Path("private/cues.json"))
    compare = cmd.add_parser("compare")
    compare.add_argument("--all",action="store_true",help="Compare all eight reels (default).")
    compare.add_argument("--input",type=Path)
    for action in ("prepare","render"):
        sub = cmd.add_parser(action)
        select = sub.add_mutually_exclusive_group()
        select.add_argument("--shot", choices=(*UNITS,*STUDIES))
        select.add_argument("--all",action="store_true",help="Process the full timeline (default).")
        sub.add_argument("--resume",action="store_true")
        if action=="render":
            sub.add_argument("--quality", choices=("preview","final"), default="final")
    args = parser.parse_args()
    if args.action=="v2":
        from .v2.cli import run
        run(args)
    elif args.action=="doctor":
        doctor()
    elif args.action=="analyze":
        from .measure import analyze
        analyze(args.input)
    elif args.action=="glyphs":
        from .glyphfit import fit
        fit(Path(read_index()["source"]),args.cues,args.dest)
    elif args.action=="prepare":
        from .fit import prepare
        selection = range(*{**UNITS,**STUDIES}[args.shot]) if args.shot else None
        prepare(selection,args.resume)
    elif args.action=="render":
        from .render import render
        render([args.shot] if args.shot else UNITS,args.quality,args.resume)
    elif args.action=="audio":
        from .sound import build
        build()
    elif args.action=="captions":
        from .lettering import build
        build()
    elif args.action=="export":
        from .deliver import export
        export()
    elif args.action=="compare":
        from .quality import compare
        compare(args.input or Path(read_index()["source"]))
    elif args.action=="demo":
        from .demo import build
        build()


if __name__ == "__main__":
    main()
