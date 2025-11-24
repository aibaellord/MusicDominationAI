"""
Oversampling utilities
Linear-phase up/down sampling via polyphase FIR (scipy.signal.resample_poly).
"""

from __future__ import annotations

import numpy as np
from scipy.signal import resample_poly


def upsample(audio: np.ndarray, factor: int) -> np.ndarray:
    """
    Upsample by integer factor with linear-phase response.
    """
    factor = int(max(1, factor))
    if factor == 1:
        return audio.astype(np.float32, copy=True)
    if audio.ndim == 1:
        return resample_poly(audio, up=factor, down=1).astype(np.float32)
    # Multichannel
    out = np.zeros((int(np.ceil(audio.shape[0] * factor)), audio.shape[1]), dtype=np.float32)
    for ch in range(audio.shape[1]):
        out[:, ch] = resample_poly(audio[:, ch], up=factor, down=1)
    return out


def downsample(audio: np.ndarray, factor: int) -> np.ndarray:
    """
    Downsample by integer factor with linear-phase response.
    """
    factor = int(max(1, factor))
    if factor == 1:
        return audio.astype(np.float32, copy=True)
    if audio.ndim == 1:
        return resample_poly(audio, up=1, down=factor).astype(np.float32)
    out = np.zeros((int(np.ceil(audio.shape[0] / factor)), audio.shape[1]), dtype=np.float32)
    for ch in range(audio.shape[1]):
        out[:, ch] = resample_poly(audio[:, ch], up=1, down=factor)
    return out


