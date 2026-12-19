"""Public rebuild commands and optional private inspection tools."""
from pathlib import Path

from .timeline import UNITS, STUDIES, IN, FPS, OUTPUT


def register(commands):
    group = commands.add_parser("v2", help="Generate or review the widescreen film")
    subs = group.add_subparsers(dest="step", required=True)
    for step in ("list", "audio", "captions", "export", "verify"):
        subs.add_parser(step)
    for step in ("analyze", "compare"):
        subs.add_parser(step).add_argument("--input", type=Path, required=True)
    progress = subs.add_parser("progress", help="Summarize a local comparison or inspect pen lettering")
    progress.add_argument("--report", type=Path, help="Folder containing frames.csv")
    progress.add_argument("--lettering", action="store_true", help="Compare against private V1 cues")
    for step in ("render", "build"):
        cmd = subs.add_parser(step)
        cmd.add_argument("--resume", action="store_true")
        if step == "render":
            group = cmd.add_mutually_exclusive_group()
            group.add_argument("--shot", choices=(*UNITS, *STUDIES))
            group.add_argument("--all", action="store_true")
            cmd.add_argument("--quality", choices=("preview", "final"), default="final")


def run(options):
    step = options.step
    if step == "progress":
        from .progress import review
        review(options.report, options.lettering)
        return
    if step == "list":
        for k, unit in UNITS.items():
            print(f"{k}  {(unit.start-IN)/FPS:7.3f}s   {unit.count:3} f   {unit.name}")
        return
    if step in ("analyze", "compare"):
        from .review import inspect_reference
        inspect_reference(options.input, step == "compare")
        return
    if step in ("render", "build"):
        from .render import render
        shot = getattr(options, "shot", None)
        render([shot] if shot else UNITS, getattr(options, "quality", "final"), options.resume)
    if step in ("audio", "build"):
        from .music import build
        build()
    if step in ("captions", "export", "build"):
        from .lettering import export
        OUTPUT.mkdir(parents=True, exist_ok=True)
        export(OUTPUT)
    if step in ("export", "build"):
        from .deliver import export
        export()
    if step in ("verify", "build"):
        from .deliver import verify
        verify()
