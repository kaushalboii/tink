"""Check the nib independently of paper, shot timing and film sources."""
import numpy as np

from xcm.engine import canvas
from xcm.v2.characters.strokes import K, hair, mark, oval


def _draw(spec, shift=0):
    board = canvas.Surface(330, 120)
    c = board.getCanvas()
    c.translate(shift, 0)
    mark(c, spec, K, 11)
    return board.toarray()[:, shift:shift+300, 3]


def test_press_dry_and_lift_on_a_straight():
    a = _draw("12 60 L282 60")
    width = (a[:, 22:262] > 64).sum(axis=0)
    assert width.max() >= 2*width.min() > 0
    assert width.max() > 2*(a[:, 280] > 64).sum()
    ink = a[:, 22:262].max(axis=0)
    assert ink.max() > 235 and 65 < ink.min() < 170


def test_two_contours_keep_their_own_seams_when_translated():
    spec = "32 25 Q45 100 103 71 L32 25Z M151 14 C301 7 282 109 188 91Z"
    a = _draw(spec)
    np.testing.assert_array_equal(a, _draw(spec, 13))
    assert a[25,32] and a[14,151]
    assert not a[:, 120:136].any()
    assert not a[50, 201]


def test_oval_and_split_tip_preserve_open_paper():
    board = canvas.Surface(320, 170)
    c = board.getCanvas()
    oval(c, 135, 44, 108, 32, K, w=8)
    hair(c, (10,120,110,120,220,120,312,120), K, 49, dry=2)
    a = board.toarray()[:, :, 3]
    assert a[44, 27] and a[44, 243] and not a[44, 135]
    column = a[85:, 130] > 70
    assert np.count_nonzero(column[1:] & ~column[:-1]) >= 2
    assert a[120, 130] > 210
