"""Exposure, wrist contact and seek checks for the ink chase."""

from math import cos, hypot, radians, sin

import numpy as np
import pytest

from xcm.timeline import init_cpu
from xcm.v2.characters import fugitives, pounce
from xcm.v2.render import Stage
from xcm.v2.shots import pursuit


def test_full_face_waits_for_the_landing(monkeypatch):
    init_cpu()
    stage = Stage(False)
    poses = []

    def face(c, *args, **kwargs):
        poses.append(round(kwargs["t"] * 30))

    monkeypatch.setattr(pounce, "beast", face)
    for n in (2417, 2418, 2419, 2420, 2421, 2422, 2461, 2462, 2463):
        pounce.pursuit(stage.canvas, n)
    assert poses == [2421, 2422, 2461]


def test_both_pairs_share_the_grip_above_the_road(monkeypatch):
    init_cpu()
    stage = Stage(False)
    wrist_targets = []

    def adult(c, kind, step, near, far, look, panic):
        if kind != "merchant":
            wrist_targets.append([c.p.transform().map(*p) for p in (near, far)])

    def child(c, x, y, tilt, grip, high, mother, side):
        targets = wrist_targets.pop()
        assert min(hypot(u-grip[0], v-grip[1]) for u,v in targets) < 1e-5
        assert hypot(grip[0]-x, grip[1]-y) > 14
        a = radians(tilt)
        shoulder = x+6*side*cos(a)-11*sin(a), y+6*side*sin(a)+11*cos(a)
        assert hypot(grip[0]-shoulder[0], grip[1]-shoulder[1]) == pytest.approx(hypot(10, 4))
        seen.add((n, mother))

    monkeypatch.setattr(fugitives, "_adult", adult)
    monkeypatch.setattr(fugitives, "_kid", child)
    seen = set()
    for n in range(2421, 2461):
        fugitives.chase(stage.canvas, n)
    assert seen == {(n, mom) for mom in (False, True) for n in range(2421, 2461 if mom else 2459)}
    assert not wrist_targets


def test_brush_holds_across_the_eye_then_turns():
    init_cpu()
    stage = Stage(False)

    def brush(n):
        stage.canvas.clear(0xffffffff)
        pursuit.curtain(stage.canvas, n)
        return stage.pixels[..., 0].copy()

    slash = brush(2348)
    assert slash[100, 1070] > 245
    assert slash[438, 288] < 32
    assert not np.array_equal(slash, brush(2346))
    np.testing.assert_array_equal(slash, brush(2347))
    assert brush(2349).mean() < slash.mean()


def test_roof_and_dry_brush_can_be_redrawn_out_of_order():
    init_cpu()
    stage = Stage(False)
    near = stage.frame(2481, subtitles=False)
    distant = stage.frame(2494, subtitles=False)
    assert not np.array_equal(near, distant)
    np.testing.assert_array_equal(near, stage.frame(2481, subtitles=False))
