"""
EQ Module
Parametric EQ, Linear-Phase EQ, Dynamic EQ, and Fractal (golden-ratio) EQ helpers.
"""

from __future__ import annotations

import math
from typing import Dict, List, Tuple

import numpy as np
from scipy import signal


def _db_to_linear(db: float) -> float:
    return 10.0 ** (db / 20.0)


def _biquad_peaking(f0_hz: float, q: float, gain_db: float, sr: int) -> np.ndarray:
    """
    Design a peaking EQ biquad filter in SOS form.
    """
    # Based on RBJ Audio-EQ-Cookbook
    a = _db_to_linear(gain_db)
    w0 = 2.0 * math.pi * (f0_hz / sr)
    alpha = math.sin(w0) / (2.0 * max(q, 1e-6))

    b0 = 1.0 + alpha * a
    b1 = -2.0 * math.cos(w0)
    b2 = 1.0 - alpha * a
    a0 = 1.0 + alpha / a
    a1 = -2.0 * math.cos(w0)
    a2 = 1.0 - alpha / a

    b = np.array([b0, b1, b2], dtype=np.float64) / a0
    a = np.array([1.0, a1 / a0, a2 / a0], dtype=np.float64)
    sos = signal.tf2sos(b, a)
    return sos


def _apply_sos(audio: np.ndarray, sos: np.ndarray) -> np.ndarray:
    if audio.ndim == 1:
        return signal.sosfilt(sos, audio).astype(np.float32)
    # Stereo/multichannel
    out = np.zeros_like(audio, dtype=np.float32)
    for ch in range(audio.shape[1]):
        out[:, ch] = signal.sosfilt(sos, audio[:, ch])
    return out


def apply_parametric_eq(
    audio: np.ndarray,
    sr: int,
    bands: List[Dict[str, float]],
) -> np.ndarray:
    """
    Apply a stack of peaking parametric EQ bands.
    bands: list of dicts with keys: f0 (Hz), q, gain_db
    """
    if len(bands) == 0:
        return audio
    out = audio.astype(np.float32, copy=True)
    for band in bands:
        f0 = float(band.get("f0", 1000.0))
        q = float(band.get("q", 1.0))
        gain_db = float(band.get("gain_db", 0.0))
        if f0 <= 20.0 or f0 >= sr / 2:
            continue
        if abs(gain_db) < 1e-3:
            continue
        sos = _biquad_peaking(f0, q, gain_db, sr)
        out = _apply_sos(out, sos)
    return out


def design_linear_phase_fir(
    sr: int,
    freq_points: List[Tuple[float, float]],
    num_taps: int = 513,
) -> np.ndarray:
    """
    Design a linear-phase FIR EQ with arbitrary response.
    freq_points: list of (frequency_hz, gain_linear)
    """
    if len(freq_points) < 2:
        # Flat response
        return signal.firwin(num_taps, [0.49], pass_zero="lowpass")
    # Normalize frequencies to [0,1]
    freqs = np.array([min(max(f / (sr / 2), 0.0), 1.0) for f, _ in freq_points], dtype=np.float64)
    gains = np.array([max(g, 0.0) for _, g in freq_points], dtype=np.float64)
    # Monotonic increasing freqs
    order = np.argsort(freqs)
    freqs = freqs[order]
    gains = gains[order]
    taps = signal.firwin2(num_taps, freqs, gains)
    return taps.astype(np.float64)


def apply_linear_phase_eq(audio: np.ndarray, taps: np.ndarray) -> np.ndarray:
    """
    Convolve audio with linear-phase FIR taps (same for all channels).
    """
    if audio.ndim == 1:
        return signal.fftconvolve(audio, taps, mode="same").astype(np.float32)
    out = np.zeros_like(audio, dtype=np.float32)
    for ch in range(audio.shape[1]):
        out[:, ch] = signal.fftconvolve(audio[:, ch], taps, mode="same")
    return out


def dynamic_eq(
    audio: np.ndarray,
    sr: int,
    center_hz: float,
    q: float = 1.0,
    threshold_db: float = -24.0,
    ratio: float = 2.0,
    makeup_db: float = 0.0,
) -> np.ndarray:
    """
    Simple dynamic EQ: compresses the band energy around center_hz when exceeding threshold.
    """
    # Band-pass filter to isolate the band
    w0 = center_hz / (sr / 2.0)
    bw = max(center_hz / max(q, 1e-6) / (sr / 2.0), 1e-6)
    low = max(w0 - bw / 2.0, 1e-4)
    high = min(w0 + bw / 2.0, 0.9999)
    if high <= low:
        return audio
    sos_bp = signal.butter(2, [low, high], btype="bandpass", output="sos")
    band = _apply_sos(audio, sos_bp)
    # Envelope follower (RMS)
    if band.ndim > 1:
        band_mono = np.mean(band, axis=1)
    else:
        band_mono = band
    frame = max(int(0.01 * sr), 1)
    rms = np.sqrt(
        np.convolve(band_mono**2, np.ones(frame) / frame, mode="same") + 1e-12
    )
    level_db = 20.0 * np.log10(np.maximum(rms, 1e-8))
    over_db = np.maximum(level_db - threshold_db, 0.0)
    gain_db = -over_db * (1.0 - 1.0 / max(ratio, 1.0))
    gain_lin = _db_to_linear(gain_db).astype(np.float32)
    # Apply gain to band and mix back
    if band.ndim == 1:
        band_proc = band * gain_lin
    else:
        band_proc = (band.T * gain_lin).T
    out = audio + (band_proc - band)
    if abs(makeup_db) > 1e-3:
        out = out * _db_to_linear(makeup_db)
    return out.astype(np.float32)


def fractal_eq_bands(
    base_hz: float,
    sr: int,
    num_bands: int = 6,
    q: float = 1.2,
    gain_db: float = 1.5,
    phi: float = 1.61803398875,
) -> List[Dict[str, float]]:
    """
    Generate peaking EQ bands placed along a golden-ratio series around base_hz.
    """
    bands: List[Dict[str, float]] = []
    f = base_hz
    # Expand up and down
    ups: List[float] = []
    downs: List[float] = []
    for _ in range(num_bands // 2):
        f *= phi
        ups.append(f)
    f = base_hz
    for _ in range(num_bands // 2):
        f /= phi
        downs.append(f)
    freqs = sorted([f for f in ups + downs if 20.0 < f < (sr / 2.0)])
    for f0 in freqs:
        bands.append({"f0": float(f0), "q": float(q), "gain_db": float(gain_db)})
    return bands


def apply_fractal_eq(
    audio: np.ndarray,
    sr: int,
    base_hz: float = 440.0,
    num_bands: int = 6,
    q: float = 1.2,
    gain_db: float = 1.5,
) -> np.ndarray:
    """
    Apply gentle peaking boosts at golden-ratio related frequencies to enhance musicality.
    """
    bands = fractal_eq_bands(base_hz=base_hz, sr=sr, num_bands=num_bands, q=q, gain_db=gain_db)
    return apply_parametric_eq(audio, sr, bands)


