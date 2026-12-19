"""All cues use display-order source frames, with exclusive out points."""
from dataclasses import dataclass
from pathlib import Path

FPS, RATE = 30, 48000
W, H = 2560, 1080
IN, OUT, END = 100, 3340, 3442
LENGTH = END - IN
SAMPLES = LENGTH * RATE // FPS
LOCAL = Path(".local/v2")
OUTPUT = Path("output/v2")
BASENAME = "XCM-Ink-V2"


@dataclass(frozen=True)
class Unit:
    start: int
    end: int
    module: str
    name: str

    @property
    def count(self):
        return self.end - self.start


UNITS = {
    "U01": Unit(IN, 340, "origins", "Primordial ink"),
    "U02": Unit(340, 510, "origins", "Destruction and new life"),
    "U03": Unit(510, 789, "origins", "Rival clans"),
    "U04": Unit(789, 1124, "origins", "The rise of Sha"),
    "U05": Unit(1124, 1280, "power", "Nian falls"),
    "U06": Unit(1280, 1598, "lotus", "The lotus pond"),
    "U07": Unit(1598, 2010, "village", "Gifts from strangers"),
    "U08": Unit(2010, 2315, "power", "The healing light"),
    "U09": Unit(2315, 2581, "power", "The ruse"),
    "U10": Unit(2581, 2747, "village", "A whispered secret"),
    "U11": Unit(2747, 3066, "festival", "Scarlet and gold"),
    "U12": Unit(3066, OUT, "power", "Daybreak"),
    "U13": Unit(OUT, END, "lettering", "End title"),
}
STUDIES = dict(A=(150, 270), B=(585, 690), C=(1440, 1545),
               D=(2109, 2235), E=(2316, 2400), F=(3090, 3255))


def unit_at(n):
    return next(k for k, u in UNITS.items() if u.start <= n < u.end)
