"""
Energy-Emotion Alignment Engine
Synchronizes physical energy (RMS) with emotional energy curve.
If energy lags emotion → auto gain/envelope compensation.
"""

from __future__ import annotations

from typing import Optional, Tuple

import numpy as np
from scipy import signal
from scipy.optimize import least_squares


def compute_rolling_rms(
    audio: np.ndarray,
    sr: int,
    window_size: float = 0.1,  # 100ms
) -> np.ndarray:
    """
    Compute rolling RMS over time.
    
    Args:
        audio: Input audio
        sr: Sample rate
        window_size: Window size in seconds
        
    Returns:
        RMS values over time
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    window_samples = int(window_size * sr)
    n_windows = len(mono) // window_samples
    
    rms_values = []
    for i in range(n_windows):
        start = i * window_samples
        end = start + window_samples
        window = mono[start:end]
        rms = np.sqrt(np.mean(window ** 2) + 1e-12)
        rms_values.append(rms)
    
    return np.array(rms_values, dtype=np.float32)


def compute_emotion_curve_slope(
    emotion_curve: np.ndarray,
    window_size: float = 0.1,
) -> np.ndarray:
    """
    Compute slope of emotion curve over time.
    
    Args:
        emotion_curve: Emotion values [n_samples, 3] (valence, arousal, tension)
        window_size: Window size in seconds (for time axis)
        
    Returns:
        Slope values over time
    """
    # Compute overall emotion magnitude
    emotion_magnitude = np.linalg.norm(emotion_curve, axis=1)
    
    # Compute slope (derivative)
    slope = np.diff(emotion_magnitude) / window_size
    
    # Pad to match original length
    slope = np.pad(slope, (0, 1), mode='edge')
    
    return slope.astype(np.float32)


def align_energy_to_emotion(
    audio: np.ndarray,
    sr: int,
    emotion_curve: np.ndarray,
    strength: float = 1.0,
) -> np.ndarray:
    """
    Align physical energy (RMS) to emotional energy curve.
    
    Args:
        audio: Input audio
        sr: Sample rate
        emotion_curve: Emotion curve [n_samples, 3] (valence, arousal, tension)
        strength: Alignment strength (0-1)
        
    Returns:
        Processed audio with aligned energy
    """
    if strength <= 0:
        return audio
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
        is_mono = False
    else:
        mono = audio
        is_mono = True
    
    # Compute rolling RMS
    window_size = 0.1
    rms = compute_rolling_rms(mono, sr, window_size)
    
    # Compute emotion curve slope
    emotion_slope = compute_emotion_curve_slope(emotion_curve, window_size)
    
    # Match RMS slope to emotion slope using least squares
    # Target: RMS slope should match emotion slope
    
    # Interpolate to match lengths
    n_samples = len(mono)
    n_windows = len(rms)
    
    # Create time axis for RMS
    rms_times = np.linspace(0, n_samples / sr, n_windows)
    emotion_times = np.linspace(0, n_samples / sr, len(emotion_slope))
    
    # Interpolate emotion slope to RMS times
    from scipy.interpolate import interp1d
    if len(emotion_slope) > 1:
        interp_func = interp1d(emotion_times, emotion_slope, kind='linear', fill_value='extrapolate')
        target_slope = interp_func(rms_times)
    else:
        target_slope = np.ones(n_windows) * emotion_slope[0] if len(emotion_slope) > 0 else np.ones(n_windows)
    
    # Compute current RMS slope
    rms_slope = np.diff(rms) / (window_size * sr)
    rms_slope = np.pad(rms_slope, (0, 1), mode='edge')
    
    # Compute gain adjustment to match slopes
    # If emotion slope > RMS slope → increase gain
    # If emotion slope < RMS slope → decrease gain
    
    gain_adjustments = np.ones(n_windows, dtype=np.float32)
    
    for i in range(n_windows):
        if i < len(target_slope) and i < len(rms_slope):
            target = target_slope[i]
            current = rms_slope[i]
            
            if abs(current) > 1e-6:
                # Compute gain to match slopes
                gain = 1.0 + strength * (target - current) / (abs(current) + 1e-6)
                gain_adjustments[i] = np.clip(gain, 0.1, 10.0)
    
    # Smooth gain adjustments
    b, a = signal.butter(3, 0.1, 'low')
    gain_adjustments = signal.filtfilt(b, a, gain_adjustments)
    
    # Apply gain envelope to audio
    window_samples = int(window_size * sr)
    gain_envelope = np.ones(len(mono), dtype=np.float32)
    
    for i, gain in enumerate(gain_adjustments):
        start = i * window_samples
        end = min(start + window_samples, len(mono))
        gain_envelope[start:end] = gain
    
    # Smooth envelope
    gain_envelope = signal.filtfilt(b, a, gain_envelope)
    
    # Apply gain
    processed = mono * gain_envelope
    
    # Normalize to prevent clipping
    max_val = np.max(np.abs(processed))
    if max_val > 1.0:
        processed = processed / max_val
    
    if is_mono:
        return processed.astype(np.float32)
    else:
        # Apply to all channels
        out = np.zeros_like(audio, dtype=np.float32)
        for ch in range(audio.shape[1]):
            out[:, ch] = processed
        return out


def compute_energy_emotion_correlation(
    audio: np.ndarray,
    sr: int,
    emotion_curve: np.ndarray,
) -> float:
    """
    Compute correlation between energy and emotion.
    
    Args:
        audio: Input audio
        sr: Sample rate
        emotion_curve: Emotion curve [n_samples, 3]
        
    Returns:
        Correlation coefficient (-1 to 1)
    """
    # Compute RMS
    rms = compute_rolling_rms(audio, sr)
    
    # Compute emotion magnitude
    emotion_magnitude = np.linalg.norm(emotion_curve, axis=1)
    
    # Interpolate to match lengths
    n_windows = len(rms)
    emotion_times = np.linspace(0, len(emotion_magnitude) / sr, len(emotion_magnitude))
    rms_times = np.linspace(0, len(emotion_magnitude) / sr, n_windows)
    
    from scipy.interpolate import interp1d
    if len(emotion_magnitude) > 1:
        interp_func = interp1d(emotion_times, emotion_magnitude, kind='linear', fill_value='extrapolate')
        emotion_interp = interp_func(rms_times)
    else:
        emotion_interp = np.ones(n_windows) * emotion_magnitude[0] if len(emotion_magnitude) > 0 else np.ones(n_windows)
    
    # Compute correlation
    if len(rms) > 1 and len(emotion_interp) > 1:
        correlation = np.corrcoef(rms, emotion_interp)[0, 1]
        return float(correlation) if not np.isnan(correlation) else 0.0
    
    return 0.0

