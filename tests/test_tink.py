"""Core determinism, engine, lettering, and audio synthesis checks."""
import numpy as np

from tink.lettering import CUES
from tink.music.studio import Studio
from tink.music.score import composition
from tink.render import Stage
from tink.timeline import LENGTH, RATE, SAMPLES, UNITS, unit_at


def test_timeline_is_contiguous():
    cursor = 0
    for key, unit in UNITS.items():
        assert unit.start == cursor, f"{key} gap at {cursor}"
        assert unit.end > unit.start
        assert unit.start <= unit.poster_frame < unit.end
        cursor = unit.end
    assert cursor == LENGTH
    assert unit_at(0) == "U01"
    assert unit_at(LENGTH - 1) == "U07"


def test_cold_start_determinism():
    stage = Stage(final=False)
    a = stage.frame(260).copy()
    _ = stage.frame(888)  # unrelated Mullai frame between renders
    b = stage.frame(260).copy()
    assert np.array_equal(a, b), "Frame 260 changed after drawing unrelated frame"


def test_all_units_render_nonblank():
    stage = Stage(final=False)
    for unit in UNITS.values():
        rgb = stage.frame(unit.poster_frame)
        assert rgb.shape == (540, 1280, 3)
        assert rgb.dtype == np.uint8
        assert float(rgb.std()) > 8.0, f"{unit.module} looks nearly flat/blank"


def test_audio_score_has_headroom():
    studio = Studio(samples=RATE * 6)
    notes = [n for n in composition() if n[0] < 5.0]
    assert len(notes) >= 5
    for note in notes:
        studio.play(note)
    master = studio.master()
    assert master.shape == (RATE * 6, 2)
    peak = float(np.max(np.abs(master)))
    assert 0.2 < peak <= 0.9


def test_cues_cover_five_landscapes():
    assert len(CUES) == 5
    for cue in CUES:
        assert 0 <= cue.start < cue.end <= LENGTH
        assert cue.ta and cue.en
