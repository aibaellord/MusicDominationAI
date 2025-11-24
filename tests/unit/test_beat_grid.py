import numpy as np
from modules.takemaster.beat import beat_grid


def test_beat_grid_monotonic():
    sr = 48000
    t = np.linspace(0, 2.0, int(2.0 * sr), endpoint=False)
    # Simple kick every 0.5s
    x = np.sin(2 * np.pi * 2 * t).astype(np.float32) * (np.random.randn(len(t)).astype(np.float32) * 0.01 + 0.1)
    times, frames = beat_grid(x, sr, hop_length=512)
    assert (np.diff(frames) > 0).all()
    assert (np.diff(times) > 0).all()


