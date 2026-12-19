"""Follow the hair at the temple, shoulder and last two held poses."""
import numpy as np

from xcm.engine import canvas
from xcm.timeline import init_cpu
from xcm.v2.characters import figure, turn, village_head
from xcm.v2.characters.reverse import unravel
from xcm.v2.characters.village_head import View


def test_held_nape_turns_and_clears_the_lower_field():
    init_cpu()
    surface = canvas.Surface(1280, 540)
    c = surface.getCanvas()

    def draw(n):
        c.clear(0xFFFFFFFF)
        unravel(c, n)
        return surface.toarray()[:, :, 1].copy()

    nape, pivot, release = (draw(n) for n in (2322, 2326, 2328))
    # The first view needs a solid mass behind the crown, with a trailing
    # lock to the left. On the next beat the brush sweeps up and off right.
    assert (nape[190:480, 520:900] < 106).mean() > .8
    assert (nape[200:520, 70:470] < 106).mean() > .3
    assert (pivot[:225, 870:] < 106).mean() > .25
    assert (release[386:, :970] < 106).mean() < .01
    for last, held in ((2331, release), (2325, nape), (2327, pivot)):
        np.testing.assert_array_equal(draw(last), held)


def test_sweep_continues_after_the_head_settles():
    # The root is already at its destination. The tip still has to travel.
    arcs = [turn._stream(n, -1, 6, 1) for n in (2319, 2320, 2321)]
    for arc in arcs:
        assert arc[:2] == arcs[0][:2]
    assert arcs[0][-2] < arcs[1][-2] < arcs[2][-2]
    assert arcs[2][-2] - arcs[0][-2] > 12
    assert turn._stream(2319, -1, 6, 1) == arcs[0]


def test_waking_mane_delays_the_ends_without_detaching_the_roots(monkeypatch):
    init_cpu()
    surface = canvas.Surface(32, 32)
    locks = []
    monkeypatch.setattr(village_head, "lock", lambda c, arc, *args: locks.append(arc))
    yaw = figure._wake_turn(1641)
    for lag in (yaw, figure._wake_turn(1637)):
        village_head.mane(surface.getCanvas(), 1641/30, yaw, lag, True)
    a, b = np.split(np.array([(*arc[:2], *arc[-2:]) for arc in locks]), 2)
    np.testing.assert_array_equal(a[:, :2], b[:, :2])
    # At roughly half scale both tips should displace by two or more pixels,
    # with one shoulder lifting as the other releases.
    shift = (a[:, 3]-b[:, 3])*.5
    assert shift.min() < -2 and shift.max() > 2


def test_falling_bang_leaves_the_nose_and_lip_clear():
    init_cpu()
    surface = canvas.Surface(460, 460)
    c = surface.getCanvas()
    c.translate(230, 230)
    for n in (1643, 1650, 1659, 2319, 2321):
        prayer = n >= 2319
        view = View(78 if prayer else abs(figure._wake_turn(n)), 3)
        lag = .63*(13 if prayer else view.yaw+figure._wake_turn(n-4))
        c.clear(0xFFFFFFFF)
        village_head._crown(c, n/30, view, lag, prayer, 1 if prayer else -1)
        village_head._tresses(c, view, n/30, lag, prayer)
        picture = surface.toarray()
        for x, y in (view.nose()[1], view.jaw(1)[1]):
            i, j = 230+round(y), 230+round(x)
            assert picture[i-3:i+4, j-3:j+4, :3].min() == 255, n
