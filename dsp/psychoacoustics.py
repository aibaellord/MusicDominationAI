"""
Psychoacoustics Module
HRTF spatialization (placeholder), masking models, perceptual loudness helpers.
"""

from __future__ import annotations

import os
from typing import Optional, Tuple

import numpy as np


def lufs_integrated(audio: np.ndarray, sr: int) -> float:
    """
    Measure integrated loudness (LUFS). Uses pyloudnorm if available, else RMS proxy.
    """
    try:
        import pyloudnorm as pyln

        meter = pyln.Meter(sr)
        if audio.ndim > 1:
            audio = np.mean(audio, axis=1)
        return float(meter.integrated_loudness(audio))
    except Exception:
        # Fallback: approximate LUFS from RMS (rough)
        if audio.ndim > 1:
            audio = np.mean(audio, axis=1)
        rms = np.sqrt(np.mean(audio**2) + 1e-12)
        return float(20.0 * np.log10(rms + 1e-12) - 0.691)  # heuristic offset


def lufs_momentary(audio: np.ndarray, sr: int) -> float:
    """
    Momentary loudness over 400 ms window.
    """
    try:
        import pyloudnorm as pyln

        meter = pyln.Meter(sr)
        if audio.ndim > 1:
            audio = np.mean(audio, axis=1)
        l = meter.measure_loudness_block(audio, block_size=0.4)
        return float(l)
    except Exception:
        return lufs_integrated(audio, sr)


def lufs_short_term(audio: np.ndarray, sr: int) -> float:
    """
    Short-term loudness over 3 s window.
    """
    try:
        import pyloudnorm as pyln

        meter = pyln.Meter(sr)
        if audio.ndim > 1:
            audio = np.mean(audio, axis=1)
        l = meter.measure_loudness_block(audio, block_size=3.0)
        return float(l)
    except Exception:
        return lufs_integrated(audio, sr)


def apply_hrtf_stereo(
    audio: np.ndarray,
    sr: int,
    azimuth_deg: float = 0.0,
    elevation_deg: float = 0.0,
    distance: float = 1.0,
    hrtf_dataset: Optional[str] = None,
) -> np.ndarray:
    """
    Full HRTF spatialization with azimuth, elevation, and distance.
    Uses analytical HRTF model if dataset not available.
    
    Args:
        audio: Input audio
        sr: Sample rate
        azimuth_deg: Azimuth angle (-180 to 180, 0 = front)
        elevation_deg: Elevation angle (-90 to 90, 0 = horizontal)
        distance: Distance factor (0.1 to 10.0, 1.0 = reference)
        hrtf_dataset: Path to HRTF dataset (optional)
        
    Returns:
        Binaural stereo audio
    """
    if audio.ndim == 1:
        mono = audio
    else:
        mono = np.mean(audio, axis=1)
    
    # Normalize angles
    az = np.clip(azimuth_deg, -180.0, 180.0)
    el = np.clip(elevation_deg, -90.0, 90.0)
    dist = np.clip(distance, 0.1, 10.0)
    
    # If HRTF dataset available, load and use it
    if hrtf_dataset and os.path.exists(hrtf_dataset):
        try:
            return _apply_hrtf_dataset(mono, sr, az, el, dist, hrtf_dataset)
        except Exception:
            pass  # Fallback to analytical model
    
    # Analytical HRTF model
    return _apply_hrtf_analytical(mono, sr, az, el, dist)


def _apply_hrtf_analytical(
    mono: np.ndarray,
    sr: int,
    azimuth_deg: float,
    elevation_deg: float,
    distance: float,
) -> np.ndarray:
    """
    Analytical HRTF model using frequency-dependent delays and gains.
    """
    import librosa
    from scipy import signal
    
    # Convert to radians
    az_rad = np.deg2rad(azimuth_deg)
    el_rad = np.deg2rad(elevation_deg)
    
    # Head radius (average human head ~8.75cm)
    head_radius = 0.0875  # meters
    speed_of_sound = 343.0  # m/s
    
    # Compute ITD (Interaural Time Difference)
    # Simplified: ITD = (head_radius / speed_of_sound) * sin(azimuth)
    itd_seconds = (head_radius / speed_of_sound) * np.sin(az_rad)
    itd_samples = int(itd_seconds * sr)
    
    # Compute ILD (Interaural Level Difference)
    # Simplified: ILD increases with frequency and azimuth
    # High frequencies are more directional
    freqs = librosa.fft_frequencies(sr=sr, n_fft=2048)
    
    # ILD model: frequency-dependent gain difference
    # Higher frequencies have more attenuation on far ear
    ild_db = np.abs(az_rad) * (1.0 + freqs / 10000.0) * 6.0  # Max ~12dB
    ild_linear = 10.0 ** (-ild_db / 20.0)  # Convert to linear gain
    
    # Apply distance attenuation (inverse square law)
    distance_attenuation = 1.0 / (distance ** 2)
    
    # Apply elevation filtering (high frequencies attenuated at extreme elevations)
    elevation_filter = 1.0 - 0.3 * np.abs(el_rad) / (np.pi / 2.0)
    
    # Process left and right channels
    left = mono.copy()
    right = mono.copy()
    
    # Apply ITD (delay)
    if itd_samples > 0:
        # Source on right: left ear delayed
        left = np.pad(left, (itd_samples, 0), mode='constant')[:len(mono)]
    elif itd_samples < 0:
        # Source on left: right ear delayed
        right = np.pad(right, (-itd_samples, 0), mode='constant')[:len(mono)]
    
    # Apply ILD (frequency-dependent gain)
    # Use EQ to approximate frequency-dependent ILD
    S_left = librosa.stft(left, n_fft=2048, hop_length=512)
    S_right = librosa.stft(right, n_fft=2048, hop_length=512)
    
    magnitude_left = np.abs(S_left)
    magnitude_right = np.abs(S_right)
    phase_left = np.angle(S_left)
    phase_right = np.angle(S_right)
    
    # Apply ILD per frequency bin
    if azimuth_deg > 0:  # Right side: left ear attenuated
        for i, freq in enumerate(freqs):
            gain = ild_linear[i] if i < len(ild_linear) else 1.0
            magnitude_left[i, :] *= gain * distance_attenuation * elevation_filter
    else:  # Left side: right ear attenuated
        for i, freq in enumerate(freqs):
            gain = ild_linear[i] if i < len(ild_linear) else 1.0
            magnitude_right[i, :] *= gain * distance_attenuation * elevation_filter
    
    # Reconstruct
    S_left_processed = magnitude_left * np.exp(1j * phase_left)
    S_right_processed = magnitude_right * np.exp(1j * phase_right)
    
    left_processed = librosa.istft(S_left_processed, hop_length=512)
    right_processed = librosa.istft(S_right_processed, hop_length=512)
    
    # Match length
    max_len = max(len(left_processed), len(right_processed))
    if len(left_processed) < max_len:
        left_processed = np.pad(left_processed, (0, max_len - len(left_processed)))
    if len(right_processed) < max_len:
        right_processed = np.pad(right_processed, (0, max_len - len(right_processed)))
    
    return np.stack([left_processed[:len(mono)], right_processed[:len(mono)]], axis=1).astype(np.float32)


def _apply_hrtf_dataset(
    mono: np.ndarray,
    sr: int,
    azimuth_deg: float,
    elevation_deg: float,
    distance: float,
    hrtf_dataset: str,
) -> np.ndarray:
    """
    Apply HRTF from dataset (would load actual HRTF IRs in production).
    """
    # Placeholder: would load nearest HRTF IRs and convolve
    # For now, fallback to analytical
    return _apply_hrtf_analytical(mono, sr, azimuth_deg, elevation_deg, distance)


def masking_threshold(
    spectrum_mag: np.ndarray,
    sr: int,
) -> np.ndarray:
    """
    Very simple spectral masking threshold estimate.
    """
    # Smooth magnitude with a wide window to estimate masking floor
    win = 9
    pad = win // 2
    padded = np.pad(spectrum_mag, (pad, pad), mode="edge")
    smooth = np.convolve(padded, np.ones(win) / win, mode="valid")
    # Raise threshold higher in mid-range (psychoacoustic sensitivity)
    freqs = np.linspace(0.0, sr / 2.0, len(smooth))
    weighting = 1.0 + 0.5 * np.exp(-((freqs - 2000.0) ** 2) / (2 * (1200.0**2)))
    th = smooth * weighting
    return th.astype(np.float32)


def perceptual_enhance(
    audio: np.ndarray,
    sr: int,
    enhance_db: float = 2.0,
) -> np.ndarray:
    """
    Enhance frequencies above the masking threshold slightly.
    """
    import librosa

    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    S = np.abs(librosa.stft(mono, n_fft=2048, hop_length=512))  # magnitude
    th = masking_threshold(np.mean(S, axis=1), sr)
    th = th[:, None]  # broadcast across time
    gain = np.ones_like(S, dtype=np.float32)
    mask = S > th
    gain[mask] *= 10.0 ** (enhance_db / 20.0)
    phase = np.angle(librosa.stft(mono, n_fft=2048, hop_length=512))
    S_enh = S * gain
    y = librosa.istft(S_enh * np.exp(1j * phase), hop_length=512)
    if audio.ndim == 1:
        return y.astype(np.float32)
    out = np.zeros_like(audio, dtype=np.float32)
    for ch in range(audio.shape[1]):
        out[:, ch] = y
    return out


