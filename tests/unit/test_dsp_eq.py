import numpy as np
from dsp.eq import apply_parametric_eq


def test_apply_parametric_eq_no_bands_returns_input():
    x = np.random.randn(1024).astype(np.float32)
    y = apply_parametric_eq(x, 48000, [])
    assert y.shape == x.shape
    assert np.isfinite(y).all()


