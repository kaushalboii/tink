"""Verify the synthesizer without a local score or any input media."""
import json
import wave

import numpy as np
import pytest

from xcm import sound


def _phrase():
    return {
        "bpm": 120, "offset": .02, "seed": 17,
        "flute": [[-.2, .9, 62, 1., .34], [1, 1.2, 69, .91, -.8]],
        "bass": [[1, 38, 1.]], "strings": [[0, 1.4, [50, 57], .78]],
        "zither": [[.5, 74, .8, -.4]], "kicks": [[0, 1.], [1.9, 1.1]],
        "claps": [[1, 1.]], "hats": [[.5, 1., False], [1.5, .7, True]],
        "effects": [["rush", .13, .43, .028, .1], ["spark", .39, .85, .05, -.21]],
    }


def test_synthetic_mix():
    clip = sound.render(_phrase(), frames=15)
    assert clip.shape == (24_000, 2)
    assert clip.dtype == np.float32
    assert np.isfinite(clip).all()
    assert .1 < np.max(np.abs(clip)) <= .757
    assert np.std(clip[:, 0] - clip[:, 1]) > .005
    assert not np.any(clip[[0, -1]])
    np.testing.assert_array_equal(clip, sound.render(_phrase(), frames=15))


def test_score_timing_and_note_frequency():
    studio = sound._Studio({"bpm": 120, "offset": .25, "a4": 442}, 48_000)
    assert studio.at(2) == pytest.approx(.75)
    assert studio.hz(57) == pytest.approx(221)
    studio.add(-2 / sound.RATE, np.arange(5))
    studio.add(1 - 2 / sound.RATE, np.arange(5) + 7)
    studio.add(2, np.ones(3))
    assert list(studio.music[:4, 0]) == [2, 3, 4, 0]
    assert list(studio.music[-3:, 1]) == [0, 7, 8]


def test_build_with_temporary_score(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "private").mkdir()
    (tmp_path / "private/score.json").write_text(json.dumps(_phrase()), encoding="utf8")
    path = sound.build()
    assert path.name == "XCM-Ink-Soundtrack.wav"
    with wave.open(str(path), "rb") as wav:
        assert wav.getparams()[:4] == (2, 3, 48_000, 1_401_600)
        data = np.frombuffer(wav.readframes(24_000), dtype=np.uint8).reshape(-1, 3)
    values = np.zeros((len(data), 4), np.uint8)
    values[:, 1:] = data
    signed = values.view("<i4")[:, 0] >> 8
    assert signed.min() < -100_000 and signed.max() > 100_000
    assert np.max(np.abs(signed)) < 6_400_000
