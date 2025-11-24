"""
Delay Module
Multi-tap, modulated, ping-pong, and fractal delay helpers.
"""

from __future__ import annotations

import math
from typing import Iterable, List, Optional, Sequence, Tuple

import numpy as np


def _sine_lfo(length: int, rate_hz: float, sr: int, depth: float) -> np.ndarray:
    t = np.arange(length) / float(sr)
    return depth * np.sin(2.0 * math.pi * rate_hz * t).astype(np.float32)


def multi_tap_delay(
    audio: np.ndarray,
    sr: int,
    taps_ms: Sequence[float],
    gains: Optional[Sequence[float]] = None,
    feedback: float = 0.0,
    wet: float = 0.25,
) -> np.ndarray:
    """
    Offline multi-tap delay (mono or stereo).
    """
    if len(taps_ms) == 0 or wet <= 1e-6:
        return audio.astype(np.float32, copy=True)
    taps = [max(int(t * 1e-3 * sr), 1) for t in taps_ms]
    gains = list(gains) if gains is not None else [1.0] * len(taps)
    length = len(audio) if audio.ndim == 1 else audio.shape[0]
    wet_buf = np.zeros((length,), dtype=np.float32)
    dry = audio if audio.ndim == 1 else np.mean(audio, axis=1)

    # Simple delay-line implementation
    for i, d in enumerate(taps):
        g = float(gains[i])
        buf = np.zeros_like(wet_buf)
        for n in range(length):
            xn = dry[n]
            yn = 0.0
            if n - d >= 0:
                yn = buf[n - d] * feedback + xn
            buf[n] = yn
        wet_buf += g * buf

    out_mono = (1.0 - wet) * dry + wet * wet_buf
    if audio.ndim == 1:
        return out_mono.astype(np.float32)
    out = np.zeros_like(audio, dtype=np.float32)
    for ch in range(audio.shape[1]):
        out[:, ch] = out_mono
    return out


def ping_pong_delay(
    audio: np.ndarray,
    sr: int,
    delay_ms: float = 350.0,
    feedback: float = 0.35,
    wet: float = 0.25,
) -> np.ndarray:
    """
    Stereo ping-pong delay.
    """
    d = max(int(delay_ms * 1e-3 * sr), 1)
    if audio.ndim == 1:
        dry_l = dry_r = audio
    else:
        dry_l = audio[:, 0]
        dry_r = audio[:, 1] if audio.shape[1] > 1 else audio[:, 0]
    length = len(dry_l)
    buf_l = np.zeros(length, dtype=np.float32)
    buf_r = np.zeros(length, dtype=np.float32)
    out_l = np.copy(dry_l).astype(np.float32)
    out_r = np.copy(dry_r).astype(np.float32)
    for n in range(length):
        # Left delayed from right, and vice-versa
        dl = buf_r[n - d] if n - d >= 0 else 0.0
        dr = buf_l[n - d] if n - d >= 0 else 0.0
        buf_l[n] = dry_l[n] + feedback * dl
        buf_r[n] = dry_r[n] + feedback * dr
        out_l[n] = (1.0 - wet) * dry_l[n] + wet * dl
        out_r[n] = (1.0 - wet) * dry_r[n] + wet * dr
    if audio.ndim == 1:
        return ((out_l + out_r) * 0.5).astype(np.float32)
    out = np.stack([out_l, out_r], axis=1)
    return out.astype(np.float32)


def modulated_delay(
    audio: np.ndarray,
    sr: int,
    base_delay_ms: float = 25.0,
    lfo_rate_hz: float = 0.3,
    depth_ms: float = 2.0,
    wet: float = 0.25,
) -> np.ndarray:
    """
    Modulated delay for chorus/flanger-like effects.
    """
    length = len(audio) if audio.ndim == 1 else audio.shape[0]
    base_d = max(int(base_delay_ms * 1e-3 * sr), 1)
    depth_samps = int(depth_ms * 1e-3 * sr)
    lfo = _sine_lfo(length, lfo_rate_hz, sr, depth_samps).astype(np.int32)

    dry = audio if audio.ndim == 1 else np.mean(audio, axis=1)
    buf = np.zeros(length + base_d + depth_samps + 2, dtype=np.float32)
    out_mono = np.zeros(length, dtype=np.float32)

    for n in range(length):
        d = base_d + int(lfo[n])
        buf[n] = dry[n]
        delayed = buf[n - d] if n - d >= 0 else 0.0
        out_mono[n] = (1.0 - wet) * dry[n] + wet * delayed

    if audio.ndim == 1:
        return out_mono
    out = np.zeros_like(audio, dtype=np.float32)
    for ch in range(audio.shape[1]):
        out[:, ch] = out_mono
    return out


def fractal_delay(
    audio: np.ndarray,
    sr: int,
    base_ms: float = 90.0,
    phi: float = 1.61803398875,
    count: int = 4,
    wet: float = 0.25,
) -> np.ndarray:
    """
    Delay taps following golden ratio multiples for a self-similar echo pattern.
    """
    taps_ms = []
    t = base_ms
    for _ in range(count):
        taps_ms.append(t)
        t *= phi
    gains = [1.0 / (i + 1) for i in range(len(taps_ms))]
    return multi_tap_delay(audio, sr, taps_ms=taps_ms, gains=gains, feedback=0.0, wet=wet)


