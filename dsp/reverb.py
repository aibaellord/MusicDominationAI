"""
Reverb Module
Convolution reverb (IR), algorithmic (Schroeder), and adaptive/golden-ratio helpers.
"""

from __future__ import annotations

import math
from typing import Optional, Sequence

import numpy as np
from scipy import signal


class ConvolutionReverb:
    """
    Simple convolution reverb using an impulse response (IR).
    """

    def __init__(self, ir: Optional[np.ndarray] = None):
        self.ir = None if ir is None else np.asarray(ir, dtype=np.float32)

    def set_ir(self, ir: np.ndarray) -> None:
        self.ir = np.asarray(ir, dtype=np.float32)

    def process(self, audio: np.ndarray, wet: float = 0.2) -> np.ndarray:
        if self.ir is None or wet <= 1e-6:
            return audio.astype(np.float32, copy=True)
        if audio.ndim == 1:
            wet_sig = signal.fftconvolve(audio, self.ir, mode="full")[: len(audio)]
            return ((1.0 - wet) * audio + wet * wet_sig).astype(np.float32)
        out = np.zeros_like(audio, dtype=np.float32)
        for ch in range(audio.shape[1]):
            wet_sig = signal.fftconvolve(audio[:, ch], self.ir, mode="full")[: len(audio)]
            out[:, ch] = (1.0 - wet) * audio[:, ch] + wet * wet_sig
        return out


class SchroederReverb:
    """
    Lightweight algorithmic reverb using parallel combs + series allpasses.
    """

    def __init__(
        self,
        sr: int,
        comb_delays_ms: Sequence[float] = (29.7, 37.1, 41.1, 43.7),
        comb_gains: Sequence[float] = (0.773, 0.802, 0.753, 0.733),
        allpass_delays_ms: Sequence[float] = (5.0, 1.7),
        allpass_gains: Sequence[float] = (0.7, 0.7),
    ):
        self.sr = sr
        self.comb_delays = [max(int(d * 1e-3 * sr), 1) for d in comb_delays_ms]
        self.comb_gains = list(comb_gains)
        self.ap_delays = [max(int(d * 1e-3 * sr), 1) for d in allpass_delays_ms]
        self.ap_gains = list(allpass_gains)

    def process(self, audio: np.ndarray, wet: float = 0.2) -> np.ndarray:
        if wet <= 1e-6:
            return audio.astype(np.float32, copy=True)
        mono = audio if audio.ndim == 1 else np.mean(audio, axis=1)
        length = len(mono)
        # Parallel comb filters
        comb_sum = np.zeros(length, dtype=np.float32)
        for d, g in zip(self.comb_delays, self.comb_gains):
            y = np.zeros(length, dtype=np.float32)
            for n in range(length):
                xn = mono[n]
                yn = xn
                if n - d >= 0:
                    yn += g * y[n - d]
                y[n] = yn
            comb_sum += y
        comb_sum /= max(len(self.comb_delays), 1)
        # Series allpass
        ap_sig = comb_sum
        for d, g in zip(self.ap_delays, self.ap_gains):
            y = np.zeros(length, dtype=np.float32)
            for n in range(length):
                xn = ap_sig[n]
                delayed = ap_sig[n - d] if n - d >= 0 else 0.0
                yd = y[n - d] if n - d >= 0 else 0.0
                y[n] = -g * xn + delayed + g * yd
            ap_sig = y
        wet_sig = ap_sig
        if audio.ndim == 1:
            return ((1.0 - wet) * audio + wet * wet_sig).astype(np.float32)
        out = np.zeros_like(audio, dtype=np.float32)
        for ch in range(audio.shape[1]):
            out[:, ch] = (1.0 - wet) * audio[:, ch] + wet * wet_sig
        return out


def golden_ratio_taps(sr: int, base_ms: float = 50.0, phi: float = 1.61803398875, count: int = 4) -> Sequence[int]:
    """
    Return a sequence of delay taps in samples following golden ratio spacing.
    """
    taps = []
    t = base_ms
    for _ in range(count):
        taps.append(max(int(t * 1e-3 * sr), 1))
        t *= phi
    return taps


def adaptive_reverb(
    audio: np.ndarray,
    sr: int,
    emotion_vec: Optional[np.ndarray] = None,
    wet: float = 0.2,
) -> np.ndarray:
    """
    Adapt reverb parameters based on emotion vector [valence, arousal, tension, clarity].
    """
    if emotion_vec is None or len(emotion_vec) != 4:
        # Default Schroeder
        return SchroederReverb(sr).process(audio, wet=wet)
    valence, arousal, tension, clarity = [float(x) for x in emotion_vec]
    # Map emotions to reverb time and density
    base_ms = 40.0 + 60.0 * (1.0 - tension)  # more relaxed -> longer
    taps = golden_ratio_taps(sr, base_ms=base_ms, count=4)
    gains = [0.65 + 0.25 * valence] * 4
    # Build custom Schroeder
    rvb = SchroederReverb(sr, comb_delays_ms=[t * 1e3 / sr for t in taps], comb_gains=gains)
    return rvb.process(audio, wet=wet)


