"""Score coverage and stereo synthesis, without invoking a feature-length render."""

import numpy as np

from xcm.v2.music import composition
from xcm.v2.music.score import Note
from xcm.v2.music.studio import Stage
from xcm.v2.timeline import FPS, RATE, LENGTH, SAMPLES


def test_score_covers_cut_and_title():
    events = composition()
    assert events == composition()
    assert SAMPLES == 5_347_200
    assert events[0].start <= 0
    assert events[-1].start > 108
    assert max(e.start+e.duration for e in events) >= 111
    assert all(e.start < LENGTH / FPS and e.start + e.duration > 0 for e in events)
    assert all(-1 <= e.pan <= 1 and e.level > 0 for e in events)
    assert all(any(e.start <= t < e.start + e.duration for e in events) for t in range(111))


def test_bounded_seek_and_stereo():
    def phrase():
        stage = Stage(samples=RATE // 2)
        for t, name, pitch in [(-.05, "dizi", 77), (.1, "bow", 62),
                               (.2, "bell", 81), (.22, "impact", 35)]:
            stage.play(Note(t, name, .35, pitch, .23, .16))
        return stage.mix
    audio = phrase()
    np.testing.assert_array_equal(audio, phrase())
    assert audio.shape == (24_000, 2)
    assert np.isfinite(audio).all()
    assert np.std(audio[:, 0] - audio[:, 1]) > .01
