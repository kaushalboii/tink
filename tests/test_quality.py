"""Exercise the scorecard with synthetic material only."""
import csv
import json
import shutil
import subprocess

import av
import numpy as np
import pytest

from xcm import quality as q


def test_same_frame_and_shift():
    a = np.zeros((80, 80), np.uint8)
    a[20:50, 20:50] = 206
    assert q._ssim(a, a) == pytest.approx(1)
    assert q._edges(a, a) == 0
    b = np.roll(a, 2, axis=1)
    assert q._ssim(a, b) < .95
    assert 0 < q._edges(a, b) < 4
    blank = np.zeros_like(a)
    assert q._edges(a, blank) == 12
    assert q._edges(blank, blank) == 0


def test_excess_temporal_change():
    a = np.zeros((32, 32), np.uint8)
    b = np.full_like(a, 45)
    assert q._movement(a, b, (a, a)) == (0, 45, 45)
    assert q._movement(b, b, (a, a)) == (45, 45, 0)
    assert q._movement(b[:16], b[:16], (a, a)) == (45, 45, 0)
    assert q._palette(a, b) == 45
    assert q._track(a, a, None, 0)["feature_px"] is None


def test_moving_corner_tracks():
    a = np.zeros((160, 180), np.uint8)
    a[40:115, 45:125] = 220
    b = np.roll(a, 2, axis=1)
    tracked = q._track(a, b, (a, a), 0)
    assert tracked["matches"] == tracked["tracked"] == 4
    # Two pixels at analysis scale correspond to four original pixels.
    assert tracked["motion_px"] == pytest.approx(4, abs=.05)
    assert tracked["feature_px"] == pytest.approx(4, abs=.05)
    assert q._track(a, b, (a, a), 60)["motion_px"] is None


def test_lag_and_captions():
    rows = [{"reference_motion": 70 if n == 5 else 0} for n in range(14)]
    tiny = [(np.full((32, 32), int(n >= 5), np.uint8),
             np.full((32, 32), int(n >= 7), np.uint8)) for n in range(14)]
    assert q._timing(rows, tiny)[0]["lag_frames"] == 2
    packed = np.full((1080, 1280), 128, np.uint8)
    packed[:560] = 16
    packed[560:720] = 235
    y, u, v = q._planes(av.VideoFrame.from_ndarray(packed, format="yuv420p"), 560)
    assert y.shape == u.shape == v.shape == (280, 640)
    assert not y.any()
    assert u.min() == v.max() == 128


@pytest.mark.skipif(not all(map(shutil.which, ("ffmpeg", "ffprobe"))), reason="Requires FFmpeg")
def test_proof_sheet(tmp_path, monkeypatch):
    for key, value in {
        "LENGTH": 12, "CUTS": (0, 6, 12), "SAMPLES": (0, 6),
        "UNITS": {"A": (0, 6), "B": (6, 12)},
        "OUTPUT": tmp_path, "REPORT": tmp_path / "proof",
    }.items():
        monkeypatch.setattr(q, key, value)

    def encode(*args):
        subprocess.run(["ffmpeg", "-v", "error", "-nostdin", *args], cwd=tmp_path, check=True)

    encode("-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=0.4",
           "-ac", "2", "XCM-Ink-Soundtrack.wav")
    encode("-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=30:duration=0.4",
           "-i", "XCM-Ink-Soundtrack.wav", "-threads", "1", "-c:v", "libx264",
           "-vf", "setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv",
           "-preset", "ultrafast", "-c:a", "aac", "-colorspace", "bt709", "-color_trc",
           "bt709", "-color_primaries", "bt709", "XCM-Ink.mp4")
    encode("-threads", "1", "-i", "XCM-Ink.mp4", "-i", "XCM-Ink-Soundtrack.wav",
           "-map", "0:v", "-map", "1:a", "-c:a", "copy", "-threads", "1",
           "-c:v", "ffv1", "XCM-Ink-Master.mkv")

    result = q.compare(tmp_path / "XCM-Ink.mp4")
    assert result["overall"]["ssim"] == 1
    assert result["overall"]["chroma_mae"] == 0
    assert result["checked"][1]["samples"] == result["checked"][2]["samples"] == 19200
    assert json.loads((q.REPORT / "summary.json").read_text()) == result
    with (q.REPORT / "frames.csv").open(newline="") as f:
        assert len(list(csv.DictReader(f))) == 12
    assert (q.REPORT / "0-render.jpg").exists()
    assert "Verified" in (q.REPORT / "index.html").read_text(encoding="utf8")
