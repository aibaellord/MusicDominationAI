"""
Click and Pop Removal
Advanced transient detection and interpolation for restoration.
"""

from __future__ import annotations

from typing import Optional, Tuple
import numpy as np
from scipy import signal, interpolate
import librosa


def detect_clicks(
    audio: np.ndarray,
    sr: int,
    threshold: float = 3.0,
    window_size: int = 32,
) -> np.ndarray:
    """
    Detect clicks and pops using transient detection.
    
    Args:
        audio: Input audio
        sr: Sample rate
        threshold: Detection threshold (standard deviations)
        window_size: Window size for analysis
        
    Returns:
        Boolean mask indicating click locations
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute derivative (transient detection)
    diff = np.diff(mono, prepend=mono[0])
    diff_abs = np.abs(diff)
    
    # Compute local statistics
    click_mask = np.zeros(len(mono), dtype=bool)
    
    for i in range(window_size, len(mono) - window_size):
        window = diff_abs[i - window_size:i + window_size]
        mean = np.mean(window)
        std = np.std(window)
        
        # Detect outliers
        if diff_abs[i] > mean + threshold * std:
            click_mask[i] = True
    
    return click_mask


def remove_clicks_interpolation(
    audio: np.ndarray,
    sr: int,
    click_mask: Optional[np.ndarray] = None,
    method: str = "cubic",
) -> np.ndarray:
    """
    Remove clicks by interpolation.
    
    Args:
        audio: Input audio
        sr: Sample rate
        click_mask: Pre-computed click mask
        method: Interpolation method ("linear", "cubic", "spline")
        
    Returns:
        Click-removed audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    if click_mask is None:
        click_mask = detect_clicks(mono, sr)
    
    if not np.any(click_mask):
        return audio  # No clicks detected
    
    # Create interpolation
    indices = np.arange(len(mono))
    clean_indices = indices[~click_mask]
    clean_values = mono[~click_mask]
    
    if method == "linear":
        interpolator = interpolate.interp1d(clean_indices, clean_values, kind='linear', fill_value='extrapolate')
    elif method == "cubic":
        interpolator = interpolate.interp1d(clean_indices, clean_values, kind='cubic', fill_value='extrapolate', bounds_error=False)
    else:  # spline
        interpolator = interpolate.UnivariateSpline(clean_indices, clean_values, s=0, ext=3)
    
    # Interpolate click locations
    audio_clean = mono.copy()
    audio_clean[click_mask] = interpolator(indices[click_mask])
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        audio_clean = np.stack([audio_clean] * audio.shape[1], axis=1)
    
    return audio_clean.astype(np.float32)


def remove_clicks_spectral(
    audio: np.ndarray,
    sr: int,
    click_mask: Optional[np.ndarray] = None,
) -> np.ndarray:
    """
    Remove clicks using spectral repair.
    
    Args:
        audio: Input audio
        sr: Sample rate
        click_mask: Pre-computed click mask
        
    Returns:
        Click-removed audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    if click_mask is None:
        click_mask = detect_clicks(mono, sr)
    
    if not np.any(click_mask):
        return audio
    
    # Compute STFT
    S = librosa.stft(mono, n_fft=2048, hop_length=512)
    magnitude = np.abs(S)
    phase = np.angle(S)
    
    # Identify click frames
    hop_length = 512
    click_frames = []
    for i in range(len(click_mask)):
        if click_mask[i]:
            frame_idx = i // hop_length
            if 0 <= frame_idx < magnitude.shape[1]:
                click_frames.append(frame_idx)
    
    # Repair click frames by interpolating from neighbors
    for frame_idx in set(click_frames):
        if 0 < frame_idx < magnitude.shape[1] - 1:
            # Interpolate from neighbors
            magnitude[:, frame_idx] = (magnitude[:, frame_idx - 1] + magnitude[:, frame_idx + 1]) / 2.0
    
    # Reconstruct
    S_clean = magnitude * np.exp(1j * phase)
    audio_clean = librosa.istft(S_clean, hop_length=512)
    
    # Match length
    if len(audio_clean) < len(mono):
        audio_clean = np.pad(audio_clean, (0, len(mono) - len(audio_clean)))
    else:
        audio_clean = audio_clean[:len(mono)]
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        audio_clean = np.stack([audio_clean] * audio.shape[1], axis=1)
    
    return audio_clean.astype(np.float32)


def remove_hum(
    audio: np.ndarray,
    sr: int,
    frequency: float = 50.0,
    bandwidth: float = 1.0,
    harmonics: bool = True,
) -> np.ndarray:
    """
    Remove hum (50/60Hz and harmonics) using notch filters.
    
    Args:
        audio: Input audio
        sr: Sample rate
        frequency: Hum frequency (50 or 60 Hz)
        bandwidth: Notch bandwidth (Hz)
        harmonics: Remove harmonics as well
        
    Returns:
        Hum-removed audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    audio_clean = mono.copy()
    
    # Remove fundamental and harmonics
    frequencies_to_remove = [frequency]
    if harmonics:
        frequencies_to_remove.extend([frequency * 2, frequency * 3, frequency * 4])
    
    for freq in frequencies_to_remove:
        if freq < sr / 2:
            # Design notch filter
            w0 = freq / (sr / 2.0)
            bw = bandwidth / (sr / 2.0)
            q = w0 / bw
            
            # IIR notch filter
            b, a = signal.iirnotch(w0, q)
            audio_clean = signal.filtfilt(b, a, audio_clean)
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        audio_clean = np.stack([audio_clean] * audio.shape[1], axis=1)
    
    return audio_clean.astype(np.float32)


def restore_complete(
    audio: np.ndarray,
    sr: int,
    remove_noise: bool = True,
    remove_clicks: bool = True,
    remove_hum: bool = True,
    aggressiveness: float = 0.5,
) -> np.ndarray:
    """
    Complete restoration pipeline.
    
    Args:
        audio: Input audio
        sr: Sample rate
        remove_noise: Enable noise reduction
        remove_clicks: Enable click removal
        remove_hum: Enable hum removal
        aggressiveness: Overall aggressiveness (0.0-1.0)
        
    Returns:
        Restored audio
    """
    restored = audio.copy()
    
    # 1. Remove hum first (broadband)
    if remove_hum:
        restored = remove_hum(restored, sr, frequency=50.0, harmonics=True)
        restored = remove_hum(restored, sr, frequency=60.0, harmonics=True)
    
    # 2. Remove clicks (transients)
    if remove_clicks:
        restored = remove_clicks_spectral(restored, sr)
    
    # 3. Remove noise (spectral)
    if remove_noise:
        from dsp.noise_reduction import adaptive_noise_reduction
        restored = adaptive_noise_reduction(restored, sr)
    
    return restored.astype(np.float32)

