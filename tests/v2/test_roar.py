"""Perspective and exposure boundaries for Nian's change of direction."""

import numpy as np
import pytest

from xcm.timeline import init_cpu
from xcm.v2.characters import pounce
from xcm.v2.characters.dentition import arch, tooth
from xcm.v2.render import Stage
from xcm.v2.shots import power


@pytest.mark.parametrize("lower, count", [(False, 9), (True, 8)])
def test_pitched_arch_preserves_roots_and_orders_the_canines(lower, count):
    row = arch(35, lower, .3)
    assert len(row) == count
    assert all(a.depth < b.depth for a, b in zip(row, row[1:]))
    np.testing.assert_allclose([p.y for p in row], [-.3*p.depth for p in row])
    mirrored = arch(-35, lower, .3)
    np.testing.assert_allclose([p[:5] for p in row],
                               [(-p.x, *p[1:5]) for p in mirrored])
    far, near = sorted(row, key=lambda p: p.length)[-2:]
    assert far.depth < near.depth and far.width < near.width
    assert near.hook < 0 < far.hook


def test_enamel_has_a_lit_ridge_and_a_dimmer_far_row():
    init_cpu()
    stage = Stage(False)
    stage.canvas.clear(0xff000000)
    for x, far in ((70, False), (170, True)):
        tooth(stage.canvas, x, 20, 0, 100, 60, far=far)
    tone = stage.pixels[45, :, :3].mean(axis=1)
    assert tone[70] > max(tone[54], tone[86]) + 20
    assert tone[70] > tone[170] + 25


def test_three_quarter_cut_and_upward_sweep(monkeypatch):
    init_cpu()
    stage = Stage(False)
    canvas = stage.canvas
    poses = {}

    def head(c, x, y, scale, **options):
        poses[round(options["t"] * 30)] = options

    monkeypatch.setattr(power, "beast", head)
    monkeypatch.setattr(power, "streaming_mane", lambda *args: None)
    monkeypatch.setattr(pounce, "beast", head)
    monkeypatch.setattr(pounce, "flank", lambda *args: None)
    for n in range(2338, 2344):
        power._change(canvas, n)
    assert [n for n, p in poses.items() if p["quarter"]] == [2339, 2340, 2341]
    assert 0 < poses[2340]["side"] < poses[2342]["side"] == 1
    for n in range(2365, 2393):
        pounce.rear(canvas, n)
        assert poses[n]["upward"] == (2366 <= n < 2392)
    assert poses[2372]["side"] > 0 > poses[2373]["side"]
    assert min(poses[n]["openjaw"] for n in range(2369, 2392)) > .9
