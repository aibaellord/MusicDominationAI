import numpy as np
from modules.takemaster.dtw import dtw_distance


def test_dtw_distance_basic():
    a = np.array([0.0, 1.0, 2.0, 3.0], dtype=np.float32)
    b = np.array([0.0, 1.0, 2.0], dtype=np.float32)
    dist, path = dtw_distance(a, b)
    assert dist >= 0.0
    assert path.shape[0] == 2
    assert path.shape[1] > 0


