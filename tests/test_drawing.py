"""Drawing and edit tests with synthetic objects, without production inputs."""
import cv2 as cv
import numpy as np

from xcm import motion, paper
from xcm.fit import fit
from xcm.paint import draw
from xcm.paths import load, store
from xcm.timeline import H, W, UNITS, LENGTH


def test_ink_and_holes(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    page = np.full((H,W,3), 242, np.uint8)
    cv.rectangle(page,(175,200),(640,510),(15,15,15),-1)
    cv.circle(page,(400,300),43,(230,57,19),-1)
    output = tmp_path/"fitted.ink"
    store(output,list(fit(page, 26)))
    # Only low-complexity geometry should remain for this synthetic drawing.
    assert output.stat().st_size < 30000
    del page
    result = draw(load(output))
    assert result[248,260].max() < 27
    assert np.max(np.abs(result[300,400].astype(int)-[230,57,19])) < 15
    assert result[0,0].min() > 230


def test_diffusion_tile_independence():
    rng = np.random.default_rng(123)
    sample = cv.GaussianBlur(rng.integers(0,256,(H,W),np.uint8), (9,9), 1.5)
    a = paper.diffuse(sample, 256)
    b = paper.diffuse(sample, 512)
    assert np.max(cv.absdiff(a,b)) <= 1
    assert np.mean(cv.absdiff(a,b)) < .001


def test_unit_coverage_and_pin_falloff(monkeypatch):
    from xcm.paths import Plate
    assert [n for bounds in UNITS.values() for n in range(*bounds)] == list(range(LENGTH))
    keys = [[0, 10, 10, 20, 0, 0, 0], [5, 10, 10, 20, 3, 4, 0]]
    monkeypatch.setattr(motion, "controls", lambda: {"pins":[{"keys":keys}]})
    plate = Plate(0, 20, np.array([3]), np.array([[160,160],[900,160],[160,800]]))
    motion.pose([plate], 5)
    assert plate.points.tolist() == [[208,224],[900,160],[160,800]]
