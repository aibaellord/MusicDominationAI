"""
Look-ahead brickwall limiter with oversampling
True-peak limiting using oversampled domain, with attack/release smoothing.
"""

from __future__ import annotations

import numpy as np

from .oversampling import upsample, downsample


def brickwall_limiter(
    audio: np.ndarray,
    sr: int,
    ceiling_db: float = -0.1,
    lookahead_ms: float = 8.0,
    attack_ms: float = 0.5,
    release_ms: float = 50.0,
    oversample: int = 4,
) -> tuple[np.ndarray, dict]:
    """
    Apply true-peak brickwall limiting.
    Returns (processed_audio, metadata).
    """
    ceiling = 10.0 ** (ceiling_db / 20.0)
    # Oversample for true-peak handling
    y = upsample(audio, oversample) if oversample > 1 else audio.astype(np.float32, copy=True)
    osr = sr * oversample
    # Convert to mono for envelope calcs (per-channel limiting also supported)
    if y.ndim > 1:
        y_mono = np.max(np.abs(y), axis=1).astype(np.float32)
    else:
        y_mono = np.abs(y).astype(np.float32)
    # Create lookahead delay line
    la = max(int(lookahead_ms * 1e-3 * osr), 1)
    delayed = np.zeros_like(y, dtype=np.float32)
    if y.ndim == 1:
        delayed[la:] = y[:-la]
    else:
        delayed[la:, :] = y[:-la, :]
    # Compute required gain to keep peaks under ceiling
    eps = 1e-8
    needed_gain = np.ones_like(y_mono, dtype=np.float32)
    mask = y_mono > ceiling
    needed_gain[mask] = (ceiling / (y_mono[mask] + eps)).astype(np.float32)
    # Smooth gain with attack/release (in limiter world: fast attack to catch peaks)
    attack = max(int(attack_ms * 1e-3 * osr), 1)
    release = max(int(release_ms * 1e-3 * osr), 1)
    gain = np.ones_like(needed_gain, dtype=np.float32)
    for n in range(1, len(needed_gain)):
        target = min(needed_gain[n], gain[n - 1] + 1.0 / release)
        if target < gain[n - 1]:
            # Attack phase: approach down quickly
            gain[n] = gain[n - 1] + (target - gain[n - 1]) * min(1.0, 10.0 / attack)
        else:
            # Release phase: rise slowly
            gain[n] = min(1.0, gain[n - 1] + 1.0 / release)
        # Ensure we never exceed required
        gain[n] = min(gain[n], needed_gain[n])
    # Apply gain to delayed signal
    if delayed.ndim == 1:
        y_limited = delayed * gain
    else:
        y_limited = (delayed.T * gain).T
    # Downsample back if needed
    out = downsample(y_limited, oversample) if oversample > 1 else y_limited
    # Stats
    true_peak = float(np.max(np.abs(y_limited)))
    gr_db = 20.0 * np.log10(np.maximum(gain, eps))
    metadata = {
        "true_peak_db": 20.0 * np.log10(true_peak + eps),
        "max_gain_reduction_db": float(np.min(gr_db)),
        "lookahead_ms": float(lookahead_ms),
        "oversample": int(oversample),
    }
    return out.astype(np.float32), metadata


def compute_true_peak(audio: np.ndarray, sr: int, oversample: int = 4) -> float:
    """
    Compute true peak of audio (oversampled to catch inter-sample peaks).
    
    Args:
        audio: Input audio
        sr: Sample rate
        oversample: Oversampling factor
        
    Returns:
        True peak in dBFS
    """
    y = upsample(audio, oversample) if oversample > 1 else audio.astype(np.float32, copy=True)
    peak = float(np.max(np.abs(y)))
    eps = 1e-8
    return 20.0 * np.log10(peak + eps)


