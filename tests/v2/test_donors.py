"""U07 contact and edit checks on a bare stage."""
import numpy as np
import pytest

from xcm.timeline import init_cpu
from xcm.v2.characters import bearer, figure, sweets
from xcm.v2.render import Stage


def test_pass_tracks_the_same_sugar_skewer(monkeypatch):
    # Watch the transform at the nib, independent of either sleeve's geometry.
    init_cpu()
    stage = Stage(False)
    grips = []

    def candy(c, n):
        grips.append(c.p.transform().map(0., 0.))

    monkeypatch.setattr(figure, "_candy", candy)
    monkeypatch.setattr(sweets, "_candy", candy)
    for i in range(1778, 1794):
        stage.frame(i, subtitles=False)
        assert len(grips) == i-1777
        if i >= 1785:
            assert grips[-1] == pytest.approx(figure.sweet_contact(i))
    assert np.linalg.norm(np.subtract(grips[7], grips[6])) < 6


def test_fruit_seller_releases_one_tilted_basket():
    x, y, scale, *_, load = figure.basket_pose(1853)
    u, v, angle = load
    assert bearer.offer(1853) == pytest.approx((x+u*scale, y+v*scale, scale, angle))
    a, b, z, tilt = bearer.offer(1852)
    assert abs(a-x-u*scale) < 1
    assert abs(b-y-v*scale) < 1
    assert abs(z-scale) < .01
    assert abs(tilt-angle) < .1


def test_gift_dissolves_and_reverses_can_be_drawn_out_of_order():
    init_cpu()
    stage = Stage(False)
    exposures = (1746, 1819, 1849, 1853, 1886, 1904, 1937, 1980, 1996)

    def sample(n):
        return stage.frame(n, subtitles=False)[::8, ::8].copy()

    first = {n: sample(n) for n in exposures}
    for n in reversed(exposures):
        np.testing.assert_array_equal(sample(n), first[n])
