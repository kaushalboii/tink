"""Pose and registration checks that need no reference footage."""

from math import cos, hypot, radians, sin

import numpy as np
import pytest

from xcm.engine import canvas as sk
from xcm.timeline import init_cpu
from xcm.v2.characters import figure, village_head
from xcm.v2.characters.village_head import View
from xcm.v2.render import Stage
from xcm.v2.shots import power, village


def test_profile_foreshortens_the_far_eye_and_preserves_depth():
    left = View(-45, 8)
    right = View(45, 8)
    x, y, width = left.socket(1)
    assert right.socket(-1) == pytest.approx((-x, y, width))
    assert 0 < left.socket(-1)[2] < width / 2
    assert View(-70, 8).socket(-1)[2] == 0
    assert View(-70, 8).socket(1)[2] > .75
    chin = left.project(0, 115, 65)
    nose = left.project(0, 41, 115)
    assert nose[0] < chin[0] - 30


def test_waking_turn_crosses_profile_and_returns_without_a_swap():
    yaw = [figure._wake_turn(n) for n in range(1598, 1719)]
    assert min(yaw) <= -78 and abs(yaw[-1]) < 1
    assert max(abs(np.diff(yaw))) < 9
    widths = [View(a, 0).socket(-1)[2] for a in yaw]
    assert max(abs(np.diff(widths))) < .17
    assert widths[1652 - 1598] == 0
    assert widths[1666 - 1598] > .65


def test_blink_leaves_the_forehead_and_hair_untouched():
    init_cpu()
    surface = sk.Surface(500, 500)
    canvas = surface.getCanvas()
    canvas.translate(250, 250)

    def render(blink):
        canvas.clear(0xFFFFFFFF)
        village_head.portrait(canvas, 55, View(-78, 3), lag=-75, blink=blink,
                              gaze=-.5, look=.05, smile=0, mouth=0, wound=True, surprise=0)
        return surface.toarray().copy()

    opened, closed = render(0), render(1)
    np.testing.assert_array_equal(opened[:200], closed[:200])
    assert np.any(opened[220:280] != closed[220:280])


def test_standing_proportions_and_recoil():
    _, _, size, rest, *_ = figure.sweet_pose(1746)
    _, _, _, recoil, *_ = figure.sweet_pose(1776)
    assert 168 < rest.hips[1] * size < 182
    assert min(y for _, y in rest.wrists) > rest.hips[1] + 90
    assert recoil.hips[0] < rest.hips[0]
    assert recoil.elbows[1][0] > rest.elbows[1][0]
    assert recoil.wrists[1][1] < rest.wrists[1][1] - 50
    assert recoil.socket(1)[1] < recoil.socket(-1)[1]


def test_the_child_releases_at_the_receiving_hand(monkeypatch):
    init_cpu()
    contacts = []
    real = village._child

    def child(c, x, y, scale, n, pose, bun=False):
        if n == 1785:
            # Project the cuff into the field from the child side of the exchange.
            forearm = complex(84, -14) * np.exp(-43j * np.pi / 180)
            rotation = np.exp(1j * radians(-4 + 5 * sin(n * .27)))
            point = complex(x, y) + scale * (complex(42, 72) + forearm) * rotation
            contacts.append((pose, point))
        real(c, x, y, scale, n, pose, bun)

    monkeypatch.setattr(village, "_child", child)
    Stage(False).frame(1785, subtitles=False)
    assert len(contacts) == 1
    pose, received = contacts[0]
    assert pose == "empty"
    assert abs(received - complex(*figure.sweet_contact(1785))) < .01


def test_basket_take_keeps_the_head_over_the_body_and_meets_the_rim():
    for n in range(1836, 1857):
        _, _, _, pose, *_ = figure.basket_pose(n)
        assert abs(pose.shoulder[0]) < 3
        assert abs(pose.hips[0]) < 12

    def hands(n):
        x, y, size, pose, *_ = figure.basket_pose(n)
        return np.array(pose.wrists) * size + [x, y]

    distance = np.linalg.norm(hands(1853) - hands(1852), axis=1)
    assert max(distance) < 6


def test_grips_follow_the_tilted_basket_through_the_bow():
    assert figure.basket_pose(1852)[-1] is None
    for n in range(1853, 2010):
        _, _, _, pose, _, _, _, load = figure.basket_pose(n)
        x, y, angle = load
        a = radians(angle)
        (lx, ly), (rx, ry) = pose.wrists
        assert hypot(rx - lx, ry - ly) == pytest.approx(106)
        # Projecting back into the basket should keep the wrists under its rim.
        for side, (u, v) in zip((-1, 1), pose.wrists):
            assert (u-x)*cos(a) + (v-y)*sin(a) == pytest.approx(53*side)
            assert (v-y)*cos(a) - (u-x)*sin(a) == pytest.approx(40)


def test_open_palms_hold_until_the_change_to_the_inward_pose():
    open_hand = power._reach(2270)
    cheek = power._reach(2291)
    assert open_hand.lift and not open_hand.palms
    assert power._reach(2290) == open_hand
    assert open_hand.roll < 0 < cheek.roll
    assert open_hand.wrist[0] < cheek.wrist[0] < 0
    assert open_hand.wrist[1] < cheek.wrist[1]
    assert power._reach(2303) == cheek


def test_radiant_close_up_holds_the_head_until_the_dive():
    # Preview time 1:44 corresponds to source frame 3220.
    poses = [power._radiant_pose(n) for n in range(3214, 3230)]
    roll = [angle for _, _, _, angle in poses]
    assert max(roll[:10]) <= 8
    assert roll[6] < roll[-1] <= 12
    assert max(abs(np.diff(roll))) < 1.5
    assert poses[6][2] > poses[-1][2]


def test_reflection_and_reversals_are_seekable(tmp_path, monkeypatch):
    init_cpu()
    monkeypatch.chdir(tmp_path)
    stage = Stage(False)
    order = (2086, 2311, 2315, 2319, 2388, 2610, 3245, 3259)
    stills = {n: stage.frame(n, subtitles=False)[::5, ::5].copy() for n in order}
    for n in reversed(order):
        np.testing.assert_array_equal(stills[n], stage.frame(n, subtitles=False)[::5, ::5])
    for a, b in zip(order, order[1:]):
        assert np.mean(stills[a] != stills[b]) > .1
    assert not list(tmp_path.iterdir())
