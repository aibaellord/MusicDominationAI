"""
Advanced Pattern Recognition Engine
Mathematical pattern detection using Fourier analysis, wavelet transforms, chaos theory.
Detects musical patterns and predicts listener expectations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np
from scipy import fft, signal


def detect_fourier_patterns(
    audio: np.ndarray,
    sr: int,
) -> Dict:
    """
    Detect patterns using Fourier analysis.
    
    Args:
        audio: Input audio
        sr: Sample rate
        
    Returns:
        Pattern dictionary
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute FFT
    fft_signal = fft.fft(mono)
    magnitude = np.abs(fft_signal)
    freqs = fft.fftfreq(len(mono), 1.0 / sr)
    
    # Find dominant frequencies
    dominant_indices = np.argsort(magnitude)[-10:][::-1]
    dominant_freqs = freqs[dominant_indices]
    
    # Detect harmonic relationships
    harmonics = []
    if len(dominant_freqs) > 0:
        fundamental = np.abs(dominant_freqs[0])
        for freq in dominant_freqs[1:]:
            ratio = np.abs(freq) / fundamental
            if 1.9 <= ratio <= 2.1:  # ~2x (octave)
                harmonics.append(("octave", float(ratio)))
            elif 2.9 <= ratio <= 3.1:  # ~3x
                harmonics.append(("fifth", float(ratio)))
            elif 4.9 <= ratio <= 5.1:  # ~5x
                harmonics.append(("third", float(ratio)))
    
    return {
        "dominant_frequencies": [float(f) for f in dominant_freqs[:5]],
        "harmonic_relationships": harmonics,
        "spectral_centroid": float(np.sum(freqs * magnitude) / (np.sum(magnitude) + 1e-12)),
    }


def detect_wavelet_patterns(
    audio: np.ndarray,
    sr: int,
) -> Dict:
    """
    Detect patterns using wavelet transforms.
    
    Args:
        audio: Input audio
        sr: Sample rate
        
    Returns:
        Pattern dictionary
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Use scipy's continuous wavelet transform approximation
    # (Simplified - would use pywt in production)
    
    # Detect transients using high-frequency content
    from scipy import signal
    
    # High-pass filter for transient detection
    nyquist = sr / 2.0
    b, a = signal.butter(4, 5000.0 / nyquist, 'high')
    high_freq = signal.filtfilt(b, a, mono)
    
    # Find transients (peaks in high-frequency content)
    peaks, properties = signal.find_peaks(
        np.abs(high_freq),
        height=np.mean(np.abs(high_freq)) * 2.0,
        distance=int(0.01 * sr),  # Min 10ms between peaks
    )
    
    # Compute transient density
    transient_density = len(peaks) / (len(mono) / sr)
    
    return {
        "transient_count": int(len(peaks)),
        "transient_density": float(transient_density),
        "transient_locations": (peaks / sr).tolist()[:20],  # First 20
    }


def detect_chaos_patterns(
    audio: np.ndarray,
    sr: int,
    window_size: float = 0.1,
) -> Dict:
    """
    Detect patterns using chaos theory (Lyapunov exponent, fractal dimension).
    
    Args:
        audio: Input audio
        sr: Sample rate
        window_size: Window size in seconds
        
    Returns:
        Pattern dictionary
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute phase space reconstruction
    window_samples = int(window_size * sr)
    n_windows = len(mono) // window_samples
    
    lyapunov_exponents = []
    fractal_dimensions = []
    
    for i in range(n_windows):
        start = i * window_samples
        end = start + window_samples
        window = mono[start:end]
        
        if len(window) > 10:
            # Simplified Lyapunov exponent estimation
            # (Full implementation would use proper phase space reconstruction)
            diff = np.diff(window)
            if len(diff) > 1:
                # Estimate divergence rate
                divergence = np.mean(np.abs(diff))
                lyapunov = np.log(divergence + 1e-12) / window_size
                lyapunov_exponents.append(lyapunov)
            
            # Simplified fractal dimension (box-counting approximation)
            # Normalize window
            window_norm = (window - np.min(window)) / (np.max(window) - np.min(window) + 1e-12)
            # Count unique values (simplified)
            unique_ratio = len(np.unique(np.round(window_norm * 10))) / len(window_norm)
            fractal_dim = -np.log(unique_ratio + 1e-12) / np.log(10)
            fractal_dimensions.append(fractal_dim)
    
    return {
        "mean_lyapunov": float(np.mean(lyapunov_exponents)) if lyapunov_exponents else 0.0,
        "mean_fractal_dimension": float(np.mean(fractal_dimensions)) if fractal_dimensions else 1.0,
        "chaos_level": "high" if (lyapunov_exponents and np.mean(lyapunov_exponents) > 0.1) else "low",
    }


def predict_listener_expectations(
    patterns: Dict,
    current_time: float,
    duration: float,
) -> List[str]:
    """
    Predict listener expectations based on detected patterns.
    
    Args:
        patterns: Detected patterns
        current_time: Current time in track
        duration: Total duration
        
    Returns:
        List of expectation predictions
    """
    expectations = []
    
    # Analyze harmonic patterns
    if "harmonic_relationships" in patterns:
        harmonics = patterns["harmonic_relationships"]
        if len(harmonics) > 3:
            expectations.append("harmonic resolution expected")
        else:
            expectations.append("harmonic variation expected")
    
    # Analyze transient patterns
    if "transient_density" in patterns:
        density = patterns["transient_density"]
        if density > 10:
            expectations.append("high energy section - expect continuation")
        elif density < 2:
            expectations.append("low energy section - expect build-up")
    
    # Analyze temporal position
    progress = current_time / duration if duration > 0 else 0.0
    if progress < 0.25:
        expectations.append("intro section - expect main theme")
    elif progress < 0.75:
        expectations.append("middle section - expect development")
    else:
        expectations.append("outro section - expect resolution")
    
    return expectations


def adjust_mix_for_patterns(
    audio: np.ndarray,
    sr: int,
    patterns: Dict,
    strength: float = 0.5,
) -> np.ndarray:
    """
    Adjust mix based on detected patterns.
    
    Args:
        audio: Input audio
        sr: Sample rate
        patterns: Detected patterns
        strength: Adjustment strength
        
    Returns:
        Processed audio
    """
    if strength <= 0:
        return audio
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
        is_mono = False
    else:
        mono = audio
        is_mono = True
    
    processed = mono.copy()
    
    # Adjust based on transient density
    if "transient_density" in patterns:
        density = patterns["transient_density"]
        if density > 10:
            # High density: enhance transients
            from scipy import signal
            # High-pass to emphasize transients
            nyquist = sr / 2.0
            b, a = signal.butter(4, 3000.0 / nyquist, 'high')
            high_freq = signal.filtfilt(b, a, processed)
            processed = processed + high_freq * strength * 0.2
        elif density < 2:
            # Low density: smooth out
            b, a = signal.butter(3, 0.1, 'low')
            processed = signal.filtfilt(b, a, processed)
    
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


def analyze_patterns(
    audio: np.ndarray,
    sr: int,
) -> Dict:
    """
    Comprehensive pattern analysis.
    
    Args:
        audio: Input audio
        sr: Sample rate
        
    Returns:
        Complete pattern analysis
    """
    fourier_patterns = detect_fourier_patterns(audio, sr)
    wavelet_patterns = detect_wavelet_patterns(audio, sr)
    chaos_patterns = detect_chaos_patterns(audio, sr)
    
    # Combine patterns
    all_patterns = {
        **fourier_patterns,
        **wavelet_patterns,
        **chaos_patterns,
    }
    
    # Predict expectations
    duration = len(audio) / sr
    expectations = predict_listener_expectations(all_patterns, duration / 2.0, duration)
    
    return {
        "patterns": all_patterns,
        "expectations": expectations,
        "recommendations": adjust_mix_for_patterns.__doc__,
    }

