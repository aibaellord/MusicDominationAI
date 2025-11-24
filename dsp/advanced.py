"""
Advanced Processing
Transient shaping, harmonic enhancement, spectral morphing, timbre shaping, micro-pitch.
"""

from __future__ import annotations

import numpy as np
from typing import Optional


def transient_shaper(
    audio: np.ndarray,
    sr: int,
    attack: float = 1.5,
    sustain: float = 0.8,
    window_ms: float = 10.0,
) -> np.ndarray:
    """
    Emphasize transients and control sustain using an envelope follower.
    attack > 1.0 boosts transients; sustain < 1.0 reduces tails.
    """
    win = max(int(window_ms * 1e-3 * sr), 1)
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    # Simple envelope via absolute moving average
    env = np.convolve(np.abs(mono), np.ones(win) / win, mode="same")
    # Transient measure: difference of envelope
    diff = np.maximum(np.concatenate([[0.0], np.diff(env)]), 0.0)
    diff /= (np.max(diff) + 1e-8)
    # Gain curve
    gain = (1.0 + (attack - 1.0) * diff) * sustain
    gain = gain.astype(np.float32)
    if audio.ndim == 1:
        return (audio * gain).astype(np.float32)
    out = np.zeros_like(audio, dtype=np.float32)
    for ch in range(audio.shape[1]):
        out[:, ch] = audio[:, ch] * gain
    return out


def harmonic_enhancer(
    audio: np.ndarray,
    amount: float = 0.3,
    mode: str = "odd",
) -> np.ndarray:
    """
    Simple harmonic enhancement using waveshaping.
    mode: 'odd' (tanh-like) or 'even' (squared blend)
    """
    x = np.clip(audio, -1.0, 1.0).astype(np.float32)
    if mode == "even":
        # Blend with squared (even-harmonics)
        y = (1.0 - amount) * x + amount * np.sign(x) * (x**2)
    else:
        # Odd-harmonics (tanh-like saturation)
        y = np.tanh(x * (1.0 + 10.0 * amount))
    # Normalize back to prevent DC/overs
    peak = np.max(np.abs(y)) + 1e-8
    y = (y / peak).astype(np.float32)
    return y


def spectral_morph(
    audio: np.ndarray,
    sr: int,
    target_envelope: Optional[np.ndarray] = None,
    morph_amount: float = 0.5,
) -> np.ndarray:
    """
    Morph spectral envelope towards target envelope.
    target_envelope: magnitude per frequency bin (length n_fft//2+1)
    """
    import librosa

    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    stft = librosa.stft(mono, n_fft=2048, hop_length=512)
    mag = np.abs(stft)
    pha = np.angle(stft)
    if target_envelope is None:
        # Use smoothed average magnitude as target
        env = np.mean(mag, axis=1)
    else:
        env = target_envelope
    env = env / (np.max(env) + 1e-8)
    # Broadcast envelope across time and morph
    env2d = env[:, None]
    mag_norm = mag / (np.max(mag) + 1e-8)
    mag_morphed = (1.0 - morph_amount) * mag_norm + morph_amount * env2d
    # Rescale to original energy
    mag_morphed *= np.max(mag)
    y = librosa.istft(mag_morphed * np.exp(1j * pha), hop_length=512)
    if audio.ndim == 1:
        return y.astype(np.float32)
    out = np.zeros_like(audio, dtype=np.float32)
    for ch in range(audio.shape[1]):
        out[:, ch] = y
    return out


