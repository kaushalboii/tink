"""Authoring units use display order and half-open frame intervals."""
from pathlib import Path
import hashlib
import json
import os
import shutil
import time

ROOT = Path(".local")
OUTPUT = Path("output")
W, H, FPS, LENGTH = 1280, 720, 30, 876
CUTS = (0, 93, 141, 211, 309, 468, 585, 773, LENGTH)
UNITS = {f"S{i:02}": (a, b) for i, (a, b) in enumerate(zip(CUTS, CUTS[1:]), 1)}
STUDIES = {"A": (9, 54), "B": (477, 537), "C": (594, 645)}


def save(path, data):
    path.parent.mkdir(exist_ok=True, parents=True)
    tmp = path.with_suffix(".partial")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf8")
    tmp.replace(path)


def digest(path):
    with open(path, "rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def read_index():
    return json.loads((ROOT / "analysis.json").read_text(encoding="utf8"))


def space():
    if shutil.disk_usage(".").free < 8 * 1024**3:
        raise RuntimeError("Less than 8 GiB free. Preserve completed units and free space before resuming.")


def init_cpu():
    import cv2
    cv2.setNumThreads(2)
    cv2.ocl.setUseOpenCL(False)


class Meter:
    def __init__(self, label):
        import psutil
        self.process = psutil.Process(os.getpid())
        self.label = label
        self.t0 = time.perf_counter()

    def log(self, n, total):
        rss = self.process.memory_info()
        peak = getattr(rss, "peak_wset", rss.rss) / 2**20
        dt = time.perf_counter() - self.t0
        print(f"{self.label} {n}/{total} | {dt:.1f}s | {peak:.0f} MiB | {dt / max(1,n):.3f}s/frame", flush=True)
