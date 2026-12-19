"""Composition checks on the three depth planes and the release into the wide."""

import numpy as np

from xcm.timeline import init_cpu
from xcm.v2.render import Stage
from xcm.v2.shots import battle
from xcm.v2.shots.battle import _down_pose


def test_rise_hold_and_fall():
    poses = np.array([_down_pose(n) for n in range(668, 789)])
    assert _down_pose(708) == _down_pose(746)
    assert _down_pose(668)[0] < _down_pose(707)[0]
    assert _down_pose(747)[1] < _down_pose(758)[1] < _down_pose(768)[1]
    assert _down_pose(768) == _down_pose(788)
    assert np.abs(np.diff(poses[:, :2], axis=0)).max() < 11


def test_painted_faces_stay_clear_at_the_lock():
    init_cpu()
    stage = Stage(final=False)
    for n in (620, 622, 625):
        film = stage.frame(n, subtitles=False)
        for left, right in ((282, 426), (680, 865)):
            pixels = film[130:270, left:right].astype(int)
            pigment = pixels[:, :, 0] - pixels[:, :, 1]
            assert (pigment > 52).sum() > 1000


def test_four_distinct_performers_through_the_approach(monkeypatch):
    init_cpu()
    stage = Stage(final=False)
    actors = ("rear_scout", "rear_guard", "young_herald", "veteran")
    calls = []
    for name in actors:
        monkeypatch.setattr(battle, name, lambda c, who=name: calls.append(who))
    for n, expected in ((582, actors[:2]), (592, actors), (601, actors), (622, actors)):
        calls.clear()
        stage.frame(n, subtitles=False)
        assert tuple(calls) == expected


def test_kneeling_hands_stay_distinct_and_the_plea_releases(monkeypatch):
    init_cpu()
    stage = Stage(final=False)
    hands = []
    palms = []

    def observe(c, x, y, *args):
        hands.append(np.array(c.p.transform().map(x, y)))

    def raised(c, x, y, lift, fall):
        palms.append((lift, fall))

    monkeypatch.setattr(battle, "folded", observe)
    monkeypatch.setattr(battle, "appeal", raised)
    for n in (711, 721, 744, 752, 765, 788):
        hands.clear()
        stage.frame(n, subtitles=False)
        # Two different hands above the supporting one on the ground.
        assert len(hands) == 3
        assert 10 < np.linalg.norm(hands[0]-hands[1]) < 33
        assert hands[2][1] > hands[0][1] + 65
    assert palms[:3] == [(1, 0)]*3
    assert 0 < palms[3][1] < 1
    assert palms[4:] == [(1, 1)]*2


def test_ranks_close_in_on_each_other_and_survive_a_seek():
    init_cpu()
    stage = Stage(final=False)

    def flags(rgb):
        # Isolate the coloured flags from the grey dust and count their pixels.
        tint = rgb[:, :, 0].astype(int) - rgb[:, :, 1]
        return [np.nonzero(mask)[0] for mask in (tint > 18, tint < -12)]

    first = stage.frame(521, subtitles=False)
    red, green = flags(first)
    near_red, near_green = flags(stage.frame(555, subtitles=False))
    assert min(len(red), len(green)) > 500
    assert len(near_red) > len(red) and len(near_green) > len(green)
    assert red.mean() > near_red.mean() > near_green.mean() > green.mean()
    assert red.mean() - green.mean() > near_red.mean() - near_green.mean() + 25
    np.testing.assert_array_equal(first, stage.frame(521, subtitles=False))
