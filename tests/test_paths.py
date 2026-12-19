import numpy as np
from xcm.paths import Plate, load, store


def test_even_odd_paths(tmp_path):
    points = np.array([[0, 0], [500, 0], [0, 500], [50, 50], [100, 50], [50, 100]])
    dest = tmp_path/"drawing.ink"
    store(dest, [Plate(0, 19, np.array([3, 3]), points)])
    layer, = load(dest)
    assert layer.tone == 19
    np.testing.assert_array_equal(list(layer.rings())[1], points[3:])
    store(dest, [])
    assert not load(dest)
