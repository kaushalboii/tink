"""Depth and light on either side of the last cut."""
import numpy as np

from xcm.engine import canvas
from xcm.timeline import init_cpu
from xcm.v2.shots import daybreak, power


def test_light_expands_from_the_wrist_out_into_the_valley():
    init_cpu()
    board = canvas.Surface(640,270)
    c = board.getCanvas()
    c.scale(.5,.5)
    coverage = []
    for n in (3313,3318,3321,3324,3326,3329):
        c.clear(0xff000000)
        daybreak._light(c,n)
        white = board.pixels()[:,:,1] > 182
        coverage.append(white.mean())
        x,y = daybreak.radiance_origin(n)
        row,col = int(y/2),int(x/2)
        assert white[row-3:row+4,col-3:col+4].any()
    assert np.all(np.diff(coverage)>0)
    assert coverage[0] < .02 and coverage[-1] > .8


def test_corona_leaves_the_face_visible_at_the_crest():
    init_cpu()
    board = canvas.Surface(1280,540)
    c = board.getCanvas()
    for n in (3163,3173,3177,3182,3184):
        power._orbit(c,n)
        cheeks = board.pixels()[197:227,611:645,:3]
        assert (cheeks.max(axis=2) < 153).sum() > 10
