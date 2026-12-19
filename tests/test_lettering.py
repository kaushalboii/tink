"""Use synthetic geometry so the tests work without local production media."""

import json

import numpy as np
import pytest

from xcm import lettering


@pytest.fixture
def cue(tmp_path, monkeypatch):
    source = tmp_path / "cues.json"
    rows = [{
        "start": 3,
        "end": 40,
        "zh": "\u58a8",
        "en": "Ink",
        "paths": [[1, 406, 22, 446, 22, 446, 62, 406, 62]],
    }]
    source.write_text(json.dumps(rows), encoding="utf-8")
    monkeypatch.setattr(lettering, "_CUES", source)
    monkeypatch.setattr(lettering, "OUTPUT", tmp_path)
    cached = (lettering._read_cues, lettering._glyphs, lettering._mask_crop, lettering._lines)
    for func in cached:
        func.cache_clear()
    yield tmp_path
    for func in cached:
        func.cache_clear()


def test_ink_and_shadow_mask(cue):
    matte = lettering.mask(18)
    assert matte.shape == (720, 1280) and matte.dtype == np.uint8
    assert matte[636, 640] == matte[636, 662] == 255
    assert not matte[:594].any() and not matte[678:].any()
    assert not lettering.mask(3).any() and not lettering.mask(40).any()
    matte[:] = 0
    assert lettering.mask(39).any()


def test_bilingual_paint_preserves_input(cue, monkeypatch):
    def synthetic_type(text, face, size, width, height, tracking=0):
        ink = np.zeros((height, width), np.uint8)
        ink[height//2-5:height//2+5, width//2-10:width//2+10] = 255
        return ink

    monkeypatch.setattr(lettering, "_type", synthetic_type)
    rgb = np.full((720, 1280, 3), 92, np.uint8)
    out = lettering.paint(rgb, 18)
    assert 92 < lettering.paint(rgb, 9)[636, 640, 0] < out[636, 640, 0]
    assert out[689, 640, 0] == 255
    assert (rgb == 92).all() and (out[:594] == 92).all()
    np.testing.assert_array_equal(lettering.paint(rgb, 40), rgb)


def test_sidecars_share_frame_times(cue):
    lettering.build()
    for lang, text in (("zh", "\u58a8"), ("en", "Ink")):
        data = (cue / f"XCM-Ink.{lang}.srt").read_text(encoding="utf-8")
        assert "00:00:00,100 --> 00:00:01,333" in data and text in data
    ass = (cue / "XCM-Ink.ass").read_text(encoding="utf-8")
    assert ass.count("Dialogue: 0,0:00:00.10,0:00:01.33,") == 2
