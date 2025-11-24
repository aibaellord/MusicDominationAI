"""
Audio Restoration - Noise Reduction
Advanced noise reduction for restoration workflows.
"""

from __future__ import annotations

from typing import Optional
import numpy as np

from dsp.noise_reduction import (
    spectral_subtraction,
    wiener_filter,
    deep_learning_denoise,
    adaptive_noise_reduction,
)


def restore_audio(
    audio: np.ndarray,
    sr: int,
    noise_profile: Optional[np.ndarray] = None,
    method: str = "adaptive",
    aggressiveness: float = 0.5,
) -> np.ndarray:
    """
    Restore audio by reducing noise.
    
    Args:
        audio: Input audio (potentially noisy)
        sr: Sample rate
        noise_profile: Pre-computed noise profile
        method: "spectral_subtraction", "wiener", "deep", or "adaptive"
        aggressiveness: How aggressive (0.0-1.0)
        
    Returns:
        Restored audio
    """
    if method == "adaptive":
        return adaptive_noise_reduction(audio, sr)
    elif method == "spectral_subtraction":
        return spectral_subtraction(audio, sr, noise_profile=noise_profile, alpha=1.0 + aggressiveness * 2.0)
    elif method == "wiener":
        return wiener_filter(audio, sr, noise_profile=noise_profile)
    elif method == "deep":
        return deep_learning_denoise(audio, sr)
    else:
        return adaptive_noise_reduction(audio, sr)


def estimate_noise_profile(
    audio: np.ndarray,
    sr: int,
    noise_duration: float = 0.5,
) -> np.ndarray:
    """
    Estimate noise profile from noise-only segment (typically beginning/end).
    
    Args:
        audio: Input audio
        sr: Sample rate
        noise_duration: Duration of noise segment to analyze (seconds)
        
    Returns:
        Noise profile (magnitude spectrum)
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Use first segment as noise
    noise_samples = int(noise_duration * sr)
    noise_segment = mono[:noise_samples]
    
    # Compute STFT of noise
    import librosa
    S_noise = librosa.stft(noise_segment, n_fft=2048, hop_length=512)
    noise_profile = np.mean(np.abs(S_noise), axis=1)
    
    return noise_profile.astype(np.float32)

