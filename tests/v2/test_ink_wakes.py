"""Paper gaps and the eye reveal in Sha's first breath."""
import numpy as np

from xcm.engine import canvas as sk
from xcm.timeline import init_cpu
from xcm.v2.shots import reed, sha


def test_drag_keeps_split_bristles_registered_to_the_stroke():
    init_cpu()
    surface = sk.Surface(260,160)
    c = surface.getCanvas()

    def paint(y):
        c.clear(0xffffffff)
        reed.sweep(c,(43,y,76,y,142,y,222,y),28,reed.K,255,102)
        return surface.toarray()[y-40:y+40,:,1].copy()

    first = paint(55)
    np.testing.assert_array_equal(first,paint(106))
    # The loaded heel leaves a mass of ink. The flick ends on one hair.
    assert (first[:,90]<90).sum() > 17
    assert (first[:,220]<90).sum() < 6
    assert ((first[:,90]>90) & (first[:,90]<245)).sum() > 4


def test_paper_closes_around_the_seed_before_the_eyes_show():
    init_cpu()
    surface = sk.Surface(1280,540)
    c = surface.getCanvas()

    def drawing(n):
        sha.disaster(c,n)
        return surface.toarray()[:,:,:3].astype(int)

    early = drawing(964)
    rising = drawing(971)
    assert (early[90:395,480:950].mean(axis=2)<60).mean() < .22
    assert (rising[90:395,480:950].mean(axis=2)<60).mean() > .48
    # Use red dominance independent of the neutral background and shadows.
    for x in (546,624):
        patch = rising[353:438,x:x+75]
        assert (patch.max(axis=2)-patch[:,:,1] > 85).sum() > 29
