"""Display-order timeline for Kanchipuram — One Gold Thread (66.0 s, 1,980 frames @ 30 fps)."""
from dataclasses import dataclass

FPS = 30
RATE = 48000
FIELD_W, FIELD_H = 1280, 540
SUPERSAMPLE = 2  # 2560x1080 internal canvas -> 1280x540 crisp output
LENGTH = 1980
SAMPLES = LENGTH * RATE // FPS


@dataclass(frozen=True)
class Unit:
    start: int
    end: int
    module: str
    title: str
    ta: str
    poster_frame: int
    thumb: str

    @property
    def count(self):
        return self.end - self.start


UNITS = {
    "K01": Unit(0, 180, "cocoon", "The Cocoon", "பட்டுக் கூடு", 118, "K01_cocoon.webp"),
    "K02": Unit(180, 390, "calligraphy_line", "The Calligraphy Line", "ஒரு தங்கக் கோடு", 292, "K02_calligraphy_line.webp"),
    "K03": Unit(390, 600, "warp_threads", "Warping the Silk", "பாவோட்டம்", 506, "K03_warp_threads.webp"),
    "K04": Unit(600, 840, "flying_shuttle", "The Flying Shuttle", "பறக்கும் நாடா", 718, "K04_flying_shuttle.webp"),
    "K05": Unit(840, 1080, "korvai", "Korvai — The Interlock", "கொர்வை இணைப்பு", 1018, "K05_korvai.webp"),
    "K06": Unit(1080, 1320, "temple_border", "Temple Border", "கோயில் கரை", 1218, "K06_temple_border.webp"),
    "K07": Unit(1320, 1530, "lotus_buttis", "Lotus & Vine Buttis", "தாமரை முத்திரை", 1440, "K07_lotus_buttis.webp"),
    "K08": Unit(1530, 1710, "loom_rhythm", "The Loom's Rhythm", "தறி ஓசை", 1625, "K08_loom_rhythm.webp"),
    "K09": Unit(1710, 1860, "unfurl", "Unfurling in the Wind", "காற்றில் ஆடும் பட்டு", 1796, "K09_unfurl.webp"),
    "K10": Unit(1860, 1980, "finale", "One Gold Thread", "காஞ்சிபுரம்", 1938, "K10_finale.webp"),
}


def unit_at(n: int) -> str:
    for key, u in UNITS.items():
        if u.start <= n < u.end:
            return key
    raise IndexError(f"Frame {n} outside 0..{LENGTH - 1}")
