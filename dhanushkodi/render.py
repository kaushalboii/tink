"""2x supersampled deterministic renderer using xcm.engine canvas & paper finish."""
from importlib import import_module
import cv2 as cv
import numpy as np

from xcm.engine import canvas as sk
from xcm.engine.paper import finish
from dhanushkodi.timeline import FIELD_H, FIELD_W, SUPERSAMPLE, UNITS, unit_at


class Stage:
    def __init__(self, supersample: int = SUPERSAMPLE):
        self.scale = supersample
        self.board = sk.Surface(FIELD_W * supersample, FIELD_H * supersample)
        self.pixels = self.board.pixels()
        self.canvas = self.board.getCanvas()
        self.canvas.scale(supersample, supersample)

    def frame(self, n: int) -> np.ndarray:
        unit = UNITS[unit_at(n)]
        c = self.canvas
        c.clear(0xFFF5ECDC)
        old = c.save()
        try:
            mod = import_module(f"dhanushkodi.shots.{unit.module}")
            mod.draw(c, n)
        finally:
            c.restoreToCount(old)
        dst = (
            cv.resize(self.pixels, (FIELD_W, FIELD_H), interpolation=cv.INTER_AREA)
            if self.scale > 1
            else self.pixels
        )
        return finish(cv.cvtColor(dst, cv.COLOR_BGRA2RGB))
