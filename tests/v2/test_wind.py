"""The occlusion at the window, two winds at the clasp and suspended feet."""

import numpy as np

from xcm.engine import canvas
from xcm.timeline import init_cpu
from xcm.v2.characters import figure, turn
from xcm.v2.characters.village_head import View


def test_eye_passes_behind_the_cheek_before_the_head_stops():
    def width(n):
        return View(figure._wake_turn(n), 3).socket(1)[2]

    assert width(1645) > .55
    assert all(width(n) == 0 for n in range(1646,1658))
    assert width(1658) > .4


def test_second_wind_changes_the_outside_bend_on_a_held_head():
    for side in (-1,1):
        curl = np.array([turn._stream(n,side,6,0) for n in (2305,2306,2307,2308)])
        assert np.all(curl[:, :2] == curl[0, :2])
        before, change, after = np.linalg.norm(np.diff(curl[:, -2:],axis=0),axis=1)
        assert max(before,after) < 5 and change > 45
        # The two cubics leave and enter the shared knot on the same tangent.
        np.testing.assert_allclose(curl[:,4:6]+curl[:,8:10], 2*curl[:,6:8])


def test_two_shoes_clear_the_flying_skirt_as_the_lining_turns():
    init_cpu()
    board = canvas.Surface(280, 280)
    c = board.getCanvas()
    c.translate(140,59)
    for n in (3122,3147,3158,3163,3173,3184):
        c.clear(0xFFFFFFFF)
        figure.ascending(c,n,9,6,.48)
        low = board.toarray()[233:263, :, 0] < 110
        assert low[:,:110].sum() > 40
        assert low[:,170:].sum() > 40
        assert not low[:,121:159].any()
