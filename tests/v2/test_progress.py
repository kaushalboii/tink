"""Check the frozen comparison windows independently of any production inputs."""
import csv

import numpy as np
import pytest

from xcm.v2 import progress


def rows():
    return [dict(source=i+100, frame=i, ssim=0., edge_px=1.) for i in range(3240)]


def test_frame_weighting_and_exclusions():
    data = rows()
    for n in (510, 788, 1124, 1216, 1478, 1573, 1598, 2009, 2010, 2580, 2581, 2746, 3122, 3258):
        data[n-100]["ssim"] = 1.
    for n in (509, 789, 1217, 1477, 1574, 2747, 3121, 3259):
        data[n-100]["edge_px"] = 12.
    result = {name: (count, ssim, edge) for name, count, ssim, edge in progress.measurements(data)}
    assert result["Story"] == (3240, 14/3240, 1+88/3240)
    assert result["Nian"] == (801, 6/801, 1.)
    assert result["Ensemble"] == (953, 8/953, 1.)
    assert result["Acting"] == (1754, 14/1754, 1.)


def test_reject_incomplete_or_unaligned_comparison():
    data = rows()
    for invalid in (data[:-1], data[1:], data[::-1], data + [data[-1]]):
        with pytest.raises(ValueError):
            list(progress.measurements(invalid))
    data[200]["ssim"] = "nan"
    with pytest.raises(ValueError):
        list(progress.measurements(data))


def test_lettering_diagnostics_use_equal_height_and_keep_aspect():
    mask = np.zeros((48, 80), np.uint8)
    mask[5:37, 8:72] = 255
    mask[13:29, 24:56] = 0
    image, ratio, ink = progress._ink(mask)
    assert image.shape == (64, 128)
    assert ratio == 2 and ink == .75
    with pytest.raises(ValueError):
        progress._ink(np.zeros_like(mask))


def test_optional_report_without_local_assets(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(FileNotFoundError):
        progress.review(None, False)
    data = rows()
    with (tmp_path/"frames.csv").open("w", newline="", encoding="utf8") as stream:
        writer = csv.DictWriter(stream, fieldnames=data[0])
        writer.writeheader()
        writer.writerows(data)
    progress.review(tmp_path, False)
    assert "Acting" in capsys.readouterr().out
    assert not (tmp_path/".local").exists()
