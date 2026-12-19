"""Registration checks for the violet currents and the city reveal."""
import numpy as np
import pytest

from xcm.engine import canvas as sk
from xcm.timeline import init_cpu
from xcm.v2.characters.chimera import lion, dragon
from xcm.v2.shots import sha


def test_smoke_paths_have_different_shapes_and_travel(monkeypatch):
    init_cpu()
    surface = sk.Surface(80, 80)
    captured = []
    monkeypatch.setattr(sha, "loaded", lambda c, knots, *args: captured.append(knots))

    def path(n, right):
        captured.clear()
        sha._plume(surface.getCanvas(), n, right)
        return np.mean(np.array(captured)[:, :, :2], axis=0)

    left, right = path(812, False), path(812, True)
    # Translating a duplicate stroke leaves both centre lines identical here.
    assert np.std((right-left)[:, 0]) > 30
    l_delta = path(817, False) - left
    r_delta = path(817, True) - right
    assert np.mean(np.abs(l_delta-r_delta)) > 6
    # Even after the up-pan, neither stream should terminate on screen.
    for right in (False, True):
        x, y = path(860, right)[-1]
        assert x > 1280 or y + 44 + 360*sha.ease(860,854,863) < 0


def test_the_falling_claws_stay_attached_to_the_funnel():
    init_cpu()
    surface = sk.Surface(1280, 540)
    for n in (944, 945, 946):
        sha._maelstrom(surface.getCanvas(), n)
        # Pigment must remain present along the strand above the claws.
        strip = surface.toarray()[25:210, 645:765, :3]
        assert np.all(np.min(strip.mean(axis=2), axis=1) < 35)


@pytest.mark.parametrize("head", [lion, dragon])
def test_roar_moves_the_jaw_without_displacing_the_eyes(head):
    init_cpu()
    surface = sk.Surface(340, 290)
    c = surface.getCanvas()

    def pose(jaw):
        c.clear(0xFFFFFFFF)
        head(c, 60, 152, 1, jaw=jaw)
        return surface.toarray().copy()

    roaring, quiet = pose(1), pose(.14)
    np.testing.assert_array_equal(roaring[88:130, 60:138], quiet[88:130, 60:138])
    assert np.mean(roaring[156:238, 60:156] != quiet[156:238, 60:156]) > .04


def test_city_pullback_finishes_with_the_council_in_frame():
    x, y, z = np.array([sha._camera(n) for n in range(1024,1124)]).T
    assert np.all(np.diff(z) < 0)
    assert 1 <= z[-1] < 1.01
    assert max(abs(np.diff(x))) < 30
    assert max(abs(np.diff(y))) < 12
    # Ape, guardian, bird and serpent share the same field through the cut.
    for u, v in ((262, 232), (442, 322), (635, 274), (840, 272)):
        assert 0 < min(x[-45:] + (u-442)*z[-45:]) < 1280
        assert max(x[-45:] + (u-442)*z[-45:]) < 1280
        assert 0 < min(y[-45:] + (v-322)*z[-45:])
        assert max(y[-45:] + (v-322)*z[-45:]) < 540
