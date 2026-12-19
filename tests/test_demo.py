"""The public animation runs with no local production data."""
import cv2 as cv
import numpy as np

from xcm.demo import Crossing, FRAMES


def test_landscape_is_self_contained_and_seekable(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    cv.setNumThreads(1)
    scene = Crossing()
    first = scene.frame(0).copy()
    last = scene.frame(FRAMES-1).copy()
    assert first.shape == (720, 1280, 4)
    assert first.dtype == np.uint8
    assert np.all(first[:, :, 3] == 255)
    # The vermilion disk passes behind a distant ridge during the take.
    def disk_y(frame):
        red = frame[:, :, 0].astype(int) - frame[:, :, 1].astype(int)
        return np.nonzero(red > 65)[0].mean()

    assert disk_y(last) > disk_y(first) + 95
    assert np.array_equal(scene.frame(0), first)
    assert not list(tmp_path.iterdir())
