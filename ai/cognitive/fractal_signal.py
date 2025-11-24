"""
Fractal Signal Processing
Fractional Brownian motion modulation for organic, natural-sounding automation.
"""

from __future__ import annotations

from typing import Optional

import numpy as np


def fractional_brownian_motion(
    n_samples: int,
    hurst: float = 0.5,
    seed: Optional[int] = None,
) -> np.ndarray:
    """
    Generate fractional Brownian motion (fBm) signal.
    
    Args:
        n_samples: Number of samples
        hurst: Hurst exponent (0-1, 0.5 = Brownian motion)
        seed: Random seed
        
    Returns:
        fBm signal
    """
    if seed is not None:
        np.random.seed(seed)
    
    # Simplified fBm generation using spectral synthesis
    freqs = np.fft.fftfreq(n_samples)
    power_spectrum = np.abs(freqs) ** (-2 * hurst - 1)
    power_spectrum[0] = 0  # Remove DC
    
    # Generate random phase
    phase = np.random.uniform(0, 2 * np.pi, n_samples)
    
    # Inverse FFT
    fft_signal = np.sqrt(power_spectrum) * np.exp(1j * phase)
    fbm = np.real(np.fft.ifft(fft_signal))
    
    # Normalize
    fbm = (fbm - np.mean(fbm)) / (np.std(fbm) + 1e-12)
    
    return fbm.astype(np.float32)


def apply_fractal_modulation(
    audio: np.ndarray,
    sr: int,
    hurst: float = 0.5,
    depth: float = 0.1,
    rate: float = 1.0,
) -> np.ndarray:
    """
    Apply fractal modulation to audio.
    
    Args:
        audio: Input audio
        sr: Sample rate
        hurst: Hurst exponent
        depth: Modulation depth
        rate: Modulation rate (Hz)
        
    Returns:
        Modulated audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
        is_mono = False
    else:
        mono = audio
        is_mono = True
    
    # Generate fBm modulation signal
    n_samples = len(mono)
    modulation_samples = int(sr / rate)
    fbm = fractional_brownian_motion(modulation_samples, hurst)
    
    # Resample to audio length
    from scipy import signal
    fbm_resampled = signal.resample(fbm, n_samples)
    
    # Apply modulation
    modulation = 1.0 + depth * fbm_resampled
    processed = mono * modulation
    
    # Normalize
    max_val = np.max(np.abs(processed))
    if max_val > 1.0:
        processed = processed / max_val
    
    if is_mono:
        return processed.astype(np.float32)
    else:
        out = np.zeros_like(audio, dtype=np.float32)
        for ch in range(audio.shape[1]):
            out[:, ch] = processed
        return out

