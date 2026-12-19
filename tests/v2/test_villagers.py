"""Camera and focus changes around the supporting cast, without private footage."""
import cv2 as cv
import numpy as np
import pytest

from xcm.engine import canvas as sk
from xcm.timeline import init_cpu
from xcm.v2.characters import pond, rumour
from xcm.v2.render import Stage
from xcm.v2.shots import power


def test_pond_discovery_has_two_held_poses_and_two_single_exposures():
    # Exclude the camera and eyelids. No foot cycling during either long hold.
    init_cpu()
    board = sk.Surface(260, 200)
    c = board.getCanvas()
    c.translate(-710, -260)

    def pose(n):
        c.clear(0)
        pond.discovery(c, n)
        return board.pixels()[:, :, 3].copy()

    crouched, rising, turning, upright = map(pose, (1499, 1500, 1501, 1502))
    for n in (1478, 1484, 1493):
        np.testing.assert_array_equal(pose(n), crouched)
    for n in (1503, 1515, 1528):
        np.testing.assert_array_equal(pose(n), upright)
    for a, b in [(crouched, rising), (rising, turning), (turning, upright)]:
        assert np.count_nonzero(a[:, :94] != b[:, :94]) > 200
        assert np.count_nonzero(a[:, 100:] != b[:, 100:]) > 500
    # The low flower and the man's thrown-back forearm enter together.
    for patch in (np.s_[129:148, 24:36], np.s_[73:105, 208:245]):
        assert not crouched[patch].any()
        assert (upright[patch] > 100).sum() > 30


def test_pond_cut_under_the_lid_and_rack_focus():
    init_cpu()
    stage = Stage(False)
    for n in (1527, 1528, 1529, 1530, 1571, 1573):
        assert stage.frame(n, subtitles=False).mean() < 30
    for n in (1525, 1532, 1568):
        assert stage.frame(n, subtitles=False).mean() > 140

    def sharpness(n):
        image = stage.frame(n, subtitles=False)[:, :, 1]
        flower = image[115:360, 274:485]
        palm = image[130:335, 540:722]
        return [cv.Laplacian(part, cv.CV_32F).var() for part in (flower, palm)]

    early, hand = sharpness(1540)
    late, outstretched = sharpness(1555)
    assert late < early / 2
    assert outstretched > .75 * hand
    np.testing.assert_array_equal(sharpness(1540), [early, hand])


def test_both_groups_follow_the_village_through_defocus(monkeypatch):
    init_cpu()
    stage = Stage(False)
    offsets = []

    def record(c, n=None):
        offsets.append(c.p.transform().map(0., 0.))

    for draw in ("_reflection_village", "activity", "kindness"):
        monkeypatch.setattr(power, draw, record)
    for n in (2010, 2024, 2065, 2066, 2080):
        offsets.clear()
        stage.frame(n, subtitles=False)
        assert len(offsets) == 3
        for offset in offsets:
            assert offset == pytest.approx((-2.9 * (n - 2010), 0))


def test_whip_pan_holds_then_leaves_the_scholar_at_the_edge():
    init_cpu()
    stage = Stage(False)
    path = [rumour.pan(n) for n in range(2625, 2655)]
    assert path[3] == path[4]
    assert min(np.diff(path)) < -150
    assert max(np.diff(path)) <= 0
    # His dark sleeve used to vanish while still in the left foreground.
    for n in (2633, 2634, 2654):
        gown = stage.frame(n, subtitles=False)[278:385, :86, 1]
        assert (gown < 145).mean() > .8
