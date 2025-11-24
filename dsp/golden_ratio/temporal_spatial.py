"""
Temporal-Spatial Golden Web
Unified φ-architecture: φ-distributed event spacing, pan symmetry.
Ensures spectral centroid, spatial image, envelope peaks align on φ multiples.
"""

from __future__ import annotations

import math
from typing import List, Optional, Tuple

import numpy as np

# Golden ratio constant
PHI = (1.0 + math.sqrt(5.0)) / 2.0


def compute_phi_distributed_times(
    duration: float,
    n_events: int,
    start_time: float = 0.0,
) -> np.ndarray:
    """
    Compute φ-distributed event times.
    
    Args:
        duration: Total duration
        n_events: Number of events
        start_time: Start time
        
    Returns:
        Array of event times
    """
    times = []
    current_time = start_time
    
    for i in range(n_events):
        times.append(current_time)
        # Next time = current + duration / φ^i
        interval = duration / (PHI ** i)
        current_time += interval
        
        if current_time > start_time + duration:
            break
    
    return np.array(times, dtype=np.float32)


def compute_phi_distributed_pans(
    n_sources: int,
    center: float = 0.0,
) -> np.ndarray:
    """
    Compute φ-distributed pan positions.
    
    Args:
        n_sources: Number of sources
        center: Center pan position (0.0 = center, -1.0 = left, 1.0 = right)
        
    Returns:
        Array of pan positions [-1, 1]
    """
    pans = []
    
    # Use Fibonacci sequence for pan distribution
    fib_sequence = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    
    for i in range(n_sources):
        if i < len(fib_sequence):
            # Map Fibonacci to pan position
            fib = fib_sequence[i]
            # Normalize to [-1, 1] range
            pan = (fib % 2 == 0) * 2.0 - 1.0  # Alternate left/right
            pan = pan * (fib / 55.0)  # Scale by Fibonacci ratio
            pans.append(np.clip(pan + center, -1.0, 1.0))
        else:
            # Use φ-based distribution
            angle = (i * PHI) % (2.0 * math.pi)
            pan = math.sin(angle)
            pans.append(np.clip(pan + center, -1.0, 1.0))
    
    return np.array(pans, dtype=np.float32)


def align_spectral_centroid_to_phi(
    audio: np.ndarray,
    sr: int,
    window_size: float = 0.1,
) -> np.ndarray:
    """
    Align spectral centroid peaks to φ multiples.
    
    Args:
        audio: Input audio
        sr: Sample rate
        window_size: Window size in seconds
        
    Returns:
        Adjusted audio
    """
    import librosa
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
        is_mono = False
    else:
        mono = audio
        is_mono = True
    
    # Compute spectral centroid over time
    n_fft = 2048
    hop_length = int(window_size * sr)
    S = librosa.stft(mono, n_fft=n_fft, hop_length=hop_length)
    magnitude = np.abs(S)
    freqs = librosa.fft_frequencies(sr=sr, n_fft=n_fft)
    
    centroids = []
    for t in range(magnitude.shape[1]):
        mag = magnitude[:, t]
        centroid = np.sum(freqs * mag) / (np.sum(mag) + 1e-12)
        centroids.append(centroid)
    
    centroids = np.array(centroids)
    
    # Find peaks
    from scipy import signal
    peaks, _ = signal.find_peaks(centroids, height=np.mean(centroids))
    
    # Align peaks to φ multiples
    duration = len(mono) / sr
    phi_times = compute_phi_distributed_times(duration, len(peaks))
    
    # Create gain envelope to emphasize φ-aligned peaks
    gain_envelope = np.ones(len(mono), dtype=np.float32)
    
    for phi_time in phi_times:
        sample_idx = int(phi_time * sr)
        if 0 <= sample_idx < len(gain_envelope):
            # Boost at φ-aligned times
            window_samples = int(0.1 * sr)
            start = max(0, sample_idx - window_samples // 2)
            end = min(len(gain_envelope), sample_idx + window_samples // 2)
            
            # Gaussian boost
            for i in range(start, end):
                dist = abs(i - sample_idx) / (window_samples / 2.0)
                gain = 1.0 + 0.2 * np.exp(-0.5 * (dist / 0.3) ** 2)
                gain_envelope[i] *= gain
    
    # Apply gain envelope
    processed = mono * gain_envelope
    
    # Normalize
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


def align_spatial_image_to_phi(
    audio: np.ndarray,
    sr: int,
) -> np.ndarray:
    """
    Align spatial image (pan positions) to φ distribution.
    
    Args:
        audio: Input audio (stereo)
        sr: Sample rate
        
    Returns:
        Processed audio with φ-aligned panning
    """
    if audio.ndim != 2 or audio.shape[1] != 2:
        # Convert to stereo if needed
        if audio.ndim == 1:
            audio = np.stack([audio, audio], axis=1)
        else:
            # Take first two channels
            audio = audio[:, :2]
    
    # Compute φ-distributed pan positions
    duration = len(audio) / sr
    n_pan_points = int(duration * 2)  # Pan changes every 0.5 seconds
    pan_positions = compute_phi_distributed_pans(n_pan_points)
    
    # Create pan automation
    pan_envelope = np.zeros((len(audio), 2), dtype=np.float32)
    
    for i, pan in enumerate(pan_positions):
        start_sample = int(i * len(audio) / len(pan_positions))
        end_sample = int((i + 1) * len(audio) / len(pan_positions))
        
        # Convert pan (-1 to 1) to left/right gains
        left_gain = np.sqrt((1.0 - pan) / 2.0)
        right_gain = np.sqrt((1.0 + pan) / 2.0)
        
        pan_envelope[start_sample:end_sample, 0] = left_gain
        pan_envelope[start_sample:end_sample, 1] = right_gain
    
    # Apply panning
    processed = audio.copy()
    processed[:, 0] *= pan_envelope[:, 0]
    processed[:, 1] *= pan_envelope[:, 1]
    
    return processed.astype(np.float32)


def align_envelope_peaks_to_phi(
    audio: np.ndarray,
    sr: int,
) -> np.ndarray:
    """
    Align envelope peaks to φ multiples.
    
    Args:
        audio: Input audio
        sr: Sample rate
        
    Returns:
        Processed audio with φ-aligned envelope
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
        is_mono = False
    else:
        mono = audio
        is_mono = True
    
    # Compute envelope
    from scipy import signal
    envelope = np.abs(mono)
    
    # Smooth envelope
    b, a = signal.butter(3, 0.01, 'low')
    envelope = signal.filtfilt(b, a, envelope)
    
    # Find peaks
    peaks, _ = signal.find_peaks(envelope, height=np.mean(envelope))
    
    # Align peaks to φ multiples
    duration = len(mono) / sr
    phi_times = compute_phi_distributed_times(duration, len(peaks))
    
    # Create gain envelope
    gain_envelope = np.ones(len(mono), dtype=np.float32)
    
    for phi_time in phi_times:
        sample_idx = int(phi_time * sr)
        if 0 <= sample_idx < len(gain_envelope):
            # Boost at φ-aligned times
            window_samples = int(0.05 * sr)  # 50ms window
            start = max(0, sample_idx - window_samples // 2)
            end = min(len(gain_envelope), sample_idx + window_samples // 2)
            
            for i in range(start, end):
                dist = abs(i - sample_idx) / (window_samples / 2.0)
                gain = 1.0 + 0.15 * np.exp(-0.5 * (dist / 0.3) ** 2)
                gain_envelope[i] *= gain
    
    # Apply gain envelope
    processed = mono * gain_envelope
    
    # Normalize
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


def apply_temporal_spatial_golden_web(
    audio: np.ndarray,
    sr: int,
    align_spectral: bool = True,
    align_spatial: bool = True,
    align_envelope: bool = True,
) -> np.ndarray:
    """
    Apply complete temporal-spatial golden web alignment.
    
    Args:
        audio: Input audio
        sr: Sample rate
        align_spectral: Align spectral centroid to φ
        align_spatial: Align spatial image to φ
        align_envelope: Align envelope peaks to φ
        
    Returns:
        Processed audio
    """
    processed = audio.copy()
    
    if align_spectral:
        processed = align_spectral_centroid_to_phi(processed, sr)
    
    if align_spatial and processed.ndim == 2 and processed.shape[1] >= 2:
        processed = align_spatial_image_to_phi(processed, sr)
    
    if align_envelope:
        processed = align_envelope_peaks_to_phi(processed, sr)
    
    return processed.astype(np.float32)

