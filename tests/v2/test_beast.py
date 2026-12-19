"""Contact and timing checks for the transformation, pounce and landing."""

import numpy as np

from xcm.timeline import init_cpu
from xcm.v2.characters import pounce
from xcm.v2.render import Stage


def test_shoulders_move_over_planted_hind_paws():
    tracks = []
    for n in range(2372, 2406):
        x, y, s, (hx, hy), offsets = pounce._stance(n)
        anchors = np.array([(-51, 16), (63, 29), (hx, hy), (hx + 86, hy + 32)])
        tracks.append([x, y] + s * (anchors + offsets))
    tracks = np.array(tracks)
    np.testing.assert_allclose(tracks[:-1, 2], [[419, 461]] * 33)
    np.testing.assert_allclose(tracks[:-1, 3], [[612, 470]] * 33)
    # The forepaw lifts, plants, bears weight in the squat and then leaves.
    assert tracks[10, 0, 1] < tracks[0, 0, 1] - 100
    np.testing.assert_allclose(tracks[-9:-1, 0], [[680, 478]] * 8)
    assert tracks[-1, 2, 1] < tracks[-2, 2, 1] - 100


def test_the_roar_crosses_the_camera_before_the_crouch(monkeypatch):
    init_cpu()
    poses = {}
    stage = Stage(False)

    def head(c, x, y, scale, **options):
        poses[round(options["t"] * 30)] = options

    monkeypatch.setattr(pounce, "beast", head)
    monkeypatch.setattr(pounce, "flank", lambda *args: None)
    for n in (2366, 2371, 2376, 2384, 2398, 2404):
        pounce.rear(stage.canvas, n)
    assert poses[2366]["side"] > poses[2371]["side"] > 0
    assert poses[2384]["side"] < poses[2376]["side"] < 0
    assert poses[2384]["openjaw"] > .9
    assert poses[2398]["openjaw"] < .1
    assert poses[2404]["side"] > 0


def test_the_two_wrist_targets_survive_the_turn_over_the_ledge(monkeypatch):
    init_cpu()
    stage = Stage(False)
    contacts = []

    def record(c, t, hip, feet, stretch, fall, neck):
        for (x, y), (dx, dy) in zip(((-51., 16.), (63., 29.)), feet):
            contacts.append(c.p.transform().map(x + dx, y + dy))

    monkeypatch.setattr(pounce, "flank", record)
    for n in (2421, 2422, 2423):
        contacts.clear()
        pounce.pursuit(stage.canvas, n)
        np.testing.assert_allclose(contacts, [(868, 468), (988, 494)], atol=1e-5)


def test_wrist_paths_overlap_the_shin_during_the_push_off():
    from xcm.v2.characters.prowl import _leg

    for n in range(2349, 2411):
        _, _, _, hip, offsets = pounce._stance(n)
        for i, offset in enumerate(offsets):
            shin, toes, _, _ = _leg(0, 0, offset, i >= 2, float(n >= 2405))
            assert shin.value.intersects(toes.value)


def test_seek_across_the_fall_chase_and_miniature(tmp_path, monkeypatch):
    init_cpu()
    monkeypatch.chdir(tmp_path)
    stage = Stage(False)
    for n, m in ((1129, 1199), (2446, 2525), (2566, 2806)):
        first = stage.frame(n, subtitles=False)
        assert not np.array_equal(first, stage.frame(m, subtitles=False))
        np.testing.assert_array_equal(first, stage.frame(n, subtitles=False))
    assert not list(tmp_path.iterdir())
