"""Display-order timeline for Dhanushkodi 1964 (66.0 s, 1,980 frames @ 30 fps)."""
from dataclasses import dataclass

FPS = 30
RATE = 48000
FIELD_W, FIELD_H = 1280, 540
SUPERSAMPLE = 2  # 2560x1080 internal canvas -> 1280x540 ultra-crisp output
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

    @property
    def count(self):
        return self.end - self.start


UNITS = {
    "D01": Unit(0, 180, "map_folio", "December 22, 1964", "தனுஷ்கோடி 1964", 118),
    "D02": Unit(180, 390, "evening_town", "The Evening Town", "மாலை நேரத் துறைமுகம்", 295),
    "D03": Unit(390, 630, "pamban_bridge", "The Pamban Crossing", "பாம்பன் பாலப் பயணம்", 515),
    "D04": Unit(630, 840, "carriage", "Carriage No. 3", "மூன்றாம் பெட்டியின் விளக்கு", 735),
    "D05": Unit(840, 1050, "barometer", "The Barometer Falls", "காற்றழுத்தத் தாழ்வு", 955),
    "D06": Unit(1050, 1290, "cyclone", "Eye of the Cyclone", "புயலின் நடுவே", 1144),
    "D07": Unit(1290, 1500, "wave", "The Wall of Water", "எழுந்த கடல் சுவர்", 1412),
    "D08": Unit(1500, 1680, "silence", "Silence & Sea-Foam", "அமைதியும் நுரையும்", 1585),
    "D09": Unit(1680, 1860, "dawn_ruins", "Ghost Town at Dawn", "விடியலில் எஞ்சிய நகரம்", 1775),
    "D10": Unit(1860, 1980, "memorial", "Remembering 1964", "நினைவஞ்சலி · 1964", 1935),
}


def unit_at(n: int) -> str:
    for key, u in UNITS.items():
        if u.start <= n < u.end:
            return key
    raise IndexError(f"Frame {n} outside 0..{LENGTH - 1}")
