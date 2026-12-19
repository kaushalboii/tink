"""Check the turning head without a movie or stored drawings."""

from math import cos, radians, sin

import numpy as np
import pytest

from xcm.engine import canvas
from xcm.timeline import init_cpu
from xcm.v2.characters import figure, turn
from xcm.v2.characters.village_head import View, _head


@pytest.mark.parametrize("yaw", [0, 42, 83, 90, 107])
def test_cheek_outline_tracks_the_tangent_through_profile(yaw):
    view = View(yaw, 8)
    # An independent angular sweep of the cheek section brackets the
    # silhouette even when the camera sees the back of the head.
    points = [view.project(81*cos(radians(a)), 39, 27+69*sin(radians(a)))
              for a in range(360)]
    for side in (-1, 1):
        x, y = view.jaw(side)[0]
        extreme = max(points, key=lambda p: side*p[0])
        assert x == pytest.approx(extreme[0], abs=.005)
        assert y == pytest.approx(extreme[1], abs=.13)
        opposite = View(-yaw, 8).jaw(-side)[0]
        assert opposite == pytest.approx((-x, y))


def test_jaw_narrows_to_the_chin_and_the_ear_passes_the_pivot():
    for yaw in range(108):
        view = View(yaw, 5)
        width = np.array(view.jaw(1))[:, 0] - np.array(view.jaw(-1))[:, 0]
        assert np.all(np.diff(width) < 0)
        assert 19 < width[-1] < 25
    assert View(-60, 0).ear(1)[0][0] > 0
    assert View(-107, 0).ear(1)[0][0] < 0


@pytest.mark.parametrize("yaw", [0, 22, 40])
def test_painted_cheeks_taper_under_the_eye(yaw):
    from PySide6.QtCore import QPointF

    init_cpu()
    surface = canvas.Surface(512, 512)
    c = surface.getCanvas()
    c.clear(0xFFFFFFFF)
    c.translate(256, 256)
    c.scale(2, 2)
    outline = _head(c, View(yaw, 0), 0xFFFFFF, 1)

    def span(height):
        return sum(outline.value.contains(QPointF(x, height)) for x in range(-128, 129))

    # Measure the actual painted path, including the pad by the lips.
    assert 147 < span(39) < 166
    assert 111 < span(72) < 128
    assert 44 < span(104) < 58
    assert 7 < span(115) < 16
    # At the clasp the pen lifts before returning for a short chin accent.
    if yaw < 25:
        ink = surface.toarray()[:, :, 1]
        assert ink[256+202:256+206].min() > 145
        assert ink[256+226:256+232].min() < 110


def test_nose_turns_past_the_cheek_without_switching_contours():
    views = [View(yaw, 3) for yaw in range(108)]
    roots, tips = np.array([v.nose() for v in views]).transpose(1, 0, 2)
    # The root sinks behind the brow as the tip clears the cheek. Once
    # she looks away the cheek is the leading edge again.
    projection = tips[:, 0] - roots[:, 0]
    assert projection[0] < 0 and projection[-1] < 0
    assert np.all(projection[74:87] > 12)
    assert np.all(tips[:, 1] > roots[:, 1])
    assert np.max(np.linalg.norm(np.diff(tips, axis=0), axis=1)) < 2
    for yaw in (28, 52, 78, 89, 107):
        left = View(-yaw, 3).nose()
        np.testing.assert_allclose(left, np.array(views[yaw].nose()) * [-1, 1])


def test_nasal_root_stays_in_front_of_the_near_eye():
    for yaw in range(35, 100):
        view = View(yaw, 5)
        x, _, width = view.socket(-1)
        (root, _), (tip, _) = view.nose()
        assert x < root
        if yaw >= 65:
            assert x + 31*width < tip


def test_waking_goes_beyond_profile_and_unmasks_the_near_eye_first():
    def eyes(n):
        view = View(figure._wake_turn(n), 0)
        return tuple(view.socket(side)[2] > 0 for side in (-1, 1))

    assert eyes(1634) == (True, True)
    assert eyes(1643) == (False, True)
    assert all(eyes(n) == (False, False) for n in range(1649, 1656))
    assert eyes(1659) == (False, True)
    assert eyes(1666) == (True, True)


def test_clasp_turn_uses_the_same_head_at_increasing_angles(monkeypatch):
    init_cpu()
    surface = canvas.Surface(64, 64)
    c = surface.getCanvas()
    c.scale(.05, .05)
    angles = []

    def observe(c, t, view, lag, **expression):
        assert expression["prayer"] and expression["blink"] == 1
        angles.append(view.yaw)

    monkeypatch.setattr(turn, "portrait", observe)
    for n in (2310, 2311, 2314, 2315, 2318, 2319):
        turn.prayer_turn(c, n)
    assert np.all(np.diff(angles) > 0)
    assert angles[0] == 0 and angles[-1] > 75
