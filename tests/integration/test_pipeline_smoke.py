import numpy as np
from ai.feature_extraction import compute_basic_features


def test_compute_basic_features_smoke():
    sr = 48000
    t = np.linspace(0, 1, sr, endpoint=False)
    x = (0.1 * np.sin(2 * np.pi * 440 * t)).astype(np.float32)
    feats = compute_basic_features(x, sr)
    assert "mfcc" in feats
    assert "mel" in feats
    assert "rms" in feats


