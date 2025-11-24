import numpy as np
from modules.takemaster.crossfade import overlap_add, phase_align, phase_aligned_crossfade


def test_overlap_add_shapes():
    a = np.ones(1000, dtype=np.float32)
    b = np.ones(800, dtype=np.float32) * 0.5
    out = overlap_add(a, b, fade_len=128)
    assert len(out) == 1000 + 800 - 128
    assert np.isfinite(out).all()


def test_phase_align_small_shift():
    a = np.random.randn(2048).astype(np.float32)
    b = np.concatenate([np.zeros(20, dtype=np.float32), a])  # delay b by 20
    shift = phase_align(a, b, max_shift=128)
    assert abs(shift) <= 128


def test_phase_aligned_crossfade_runs():
    a = np.random.randn(3000).astype(np.float32)
    b = np.random.randn(2500).astype(np.float32)
    out = phase_aligned_crossfade(a, b, fade_len=64, max_shift=64)
    assert len(out) > 0
    assert np.isfinite(out).all()


