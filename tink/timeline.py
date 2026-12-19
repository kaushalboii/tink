"""Display-order integer-frame timeline for Aintinai (v1)."""
from dataclasses import dataclass
from pathlib import Path
import hashlib
import json
import shutil

FPS = 30
RATE = 48000
FIELD_W, FIELD_H = 1280, 540
# Web-friendly crisp widescreen matching XCM Ink's 2.37:1 aspect ratio
W, H = 1920, 810
SUPERSAMPLE = 2  # 2560x1080 internal canvas -> downsampled to 1920x810
LENGTH = 1350  # 45.0 seconds @ 30 fps
SAMPLES = LENGTH * RATE // FPS

LOCAL = Path(".local/v1")
OUTPUT = Path("output/v1")
DOCS_MEDIA = Path("docs/media")
BASENAME = "Tink-Aintinai-V1"


@dataclass(frozen=True)
class Unit:
    start: int
    end: int
    module: str
    tamil: str
    name: str
    subtitle: str
    poster_frame: int

    @property
    def count(self):
        return self.end - self.start


UNITS = {
    "U01": Unit(0, 150, "opening", "ஐந்திணை", "Aintinai", "Opening Kolam & Lamp", 105),
    "U02": Unit(150, 360, "neydal", "நெய்தல்", "Neydal", "Coast · Dusk", 260),
    "U03": Unit(360, 570, "kurinji", "குறிஞ்சி", "Kurinji", "Hills · Mist", 475),
    "U04": Unit(570, 780, "marudam", "மருதம்", "Marudam", "Plains · Dawn", 690),
    "U05": Unit(780, 990, "mullai", "முல்லை", "Mullai", "Forest · Monsoon", 854),
    "U06": Unit(990, 1200, "palai", "பாலை", "Palai", "Arid · Noon Wind", 1105),
    "U07": Unit(1200, 1350, "closing", "நிறைவு", "Closing", "Five Lands as One", 1290),
}


def unit_at(n: int) -> str:
    for key, unit in UNITS.items():
        if unit.start <= n < unit.end:
            return key
    raise IndexError(f"Frame {n} outside 0..{LENGTH - 1}")


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def save_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf8")
    tmp.replace(path)


def check_disk(min_gib: float = 1.0) -> None:
    free = shutil.disk_usage(".").free / (1 << 30)
    if free < min_gib:
        raise RuntimeError(f"Low disk space: {free:.2f} GiB free (need >= {min_gib:.1f} GiB)")
