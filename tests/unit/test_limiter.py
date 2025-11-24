import numpy as np
from dsp.limiter import brickwall_limiter


def test_brickwall_limiter_reduces_overs():
    sr = 48000
    t = np.linspace(0, 1, sr, endpoint=False)
    # Create a clipped sine beyond ceiling
    x = (1.2 * np.sin(2 * np.pi * 1000 * t)).astype(np.float32)
    y, meta = brickwall_limiter(x, sr, ceiling_db=-0.1, oversample=4)
    assert np.max(np.abs(y)) <= 1.0
    assert meta["true_peak_db"] <= -0.05  # within small slack


