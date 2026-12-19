"""Check the order of the opening currents and the shutter at the reverse cut."""
import numpy as np

from xcm.timeline import init_cpu
from xcm.v2.characters.flight import flight_path, radiance_origin
from xcm.v2.render import Stage
from xcm.v2.shots import current, daybreak


def test_pool_precedes_the_two_seeds(monkeypatch):
    init_cpu()
    board = Stage(False)
    # Keep the paper, the channel and the unbroken incoming wash. The two
    # small elliptical drops are the only discrete marks in this layer.
    drops = []
    monkeypatch.setattr(current, "orb", lambda c, x, y, rx, ry, col: drops.append((x, rx, col)))
    for n, count in ((172, 0), (185, 1), (205, 2), (276, 2)):
        drops.clear()
        radius, angle, _ = current.current(n)
        c = board.canvas
        c.clear(0xFFFFFFFF)
        c.save()
        c.translate(640, 270)
        current._channel(c, n, radius, angle)
        c.restore()
        assert len(drops) == count
        if n == 172:
            # Before either drop exists, wet ink already covers the centre.
            assert np.mean(board.pixels[233:307, 603:677, 1] < 80) > .8
        if count == 2:
            assert drops[0][0] < 0 < drops[1][0]
            assert drops[0][1] > drops[1][1] > 0


def test_current_rotates_and_tightens_without_a_cut():
    radius, angle, catch = np.array([current.current(n) for n in range(100, 340)]).T
    assert angle[-1]-angle[0] > 2.5
    assert 0 <= np.diff(angle).min() <= np.diff(angle).max() < .03
    assert radius[78] > 130
    assert np.max(np.diff(radius)) < 1.3
    assert catch[0] == 0 and catch[-1] == 1 and np.all(np.diff(catch) >= 0)


def test_reverse_and_luminous_contact(monkeypatch):
    init_cpu()
    controls = []
    for name in ("_sky", "dive", "departure", "_heads", "_light"):
        monkeypatch.setattr(daybreak, name, lambda c, n, part=name: controls.append((part,n)))
    stage = Stage(False)
    for n in (3257, 3258, 3312, 3313):
        daybreak.finish(stage.canvas, n)
    assert [n for k, n in controls if k == "dive"] == [3257]
    assert [n for k, n in controls if k == "departure"] == [3258, 3312, 3313]
    assert [n for k, n in controls if k == "_light"] == [3313]
    for n in range(3313, 3325):
        x,y,scale,_ = flight_path(n)
        u,v = radiance_origin(n)
        assert x < u and y > v
        np.testing.assert_allclose(np.hypot(u-x,v-y), scale*np.hypot(65,2))
