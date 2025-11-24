"""
Phase Space Visualizer
3D view (time × frequency × phase) to see energy density and coherence violations.
"""

from __future__ import annotations

from typing import Optional, Tuple

import numpy as np


def compute_phase_space(
    audio: np.ndarray,
    sr: int,
    n_fft: int = 2048,
    hop_length: int = 512,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Compute phase space representation.
    
    Args:
        audio: Input audio
        sr: Sample rate
        n_fft: FFT size
        hop_length: Hop length
        
    Returns:
        (time, frequency, phase) arrays
    """
    import librosa
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute STFT
    S = librosa.stft(mono, n_fft=n_fft, hop_length=hop_length)
    magnitude = np.abs(S)
    phase = np.angle(S)
    
    # Time axis
    times = librosa.frames_to_time(np.arange(magnitude.shape[1]), sr=sr, hop_length=hop_length)
    
    # Frequency axis
    freqs = librosa.fft_frequencies(sr=sr, n_fft=n_fft)
    
    return times, freqs, phase


def detect_coherence_violations(
    phase_space: Tuple[np.ndarray, np.ndarray, np.ndarray],
    threshold: float = np.pi / 2,
) -> np.ndarray:
    """
    Detect phase coherence violations.
    
    Args:
        phase_space: (time, frequency, phase) tuple
        threshold: Phase jump threshold
        
    Returns:
        Violation mask [time, frequency]
    """
    _, _, phase = phase_space
    
    # Compute phase differences
    phase_diff = np.diff(phase, axis=1)  # Time derivative
    
    # Wrap to [-π, π]
    phase_diff = np.angle(np.exp(1j * phase_diff))
    
    # Detect violations
    violations = np.abs(phase_diff) > threshold
    
    # Pad to match original size
    violations = np.pad(violations, ((0, 0), (0, 1)), mode='edge')
    
    return violations


def compute_energy_density(
    audio: np.ndarray,
    sr: int,
    n_fft: int = 2048,
    hop_length: int = 512,
) -> np.ndarray:
    """
    Compute energy density in phase space.
    
    Args:
        audio: Input audio
        sr: Sample rate
        n_fft: FFT size
        hop_length: Hop length
        
    Returns:
        Energy density [time, frequency]
    """
    import librosa
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute spectrogram
    S = librosa.stft(mono, n_fft=n_fft, hop_length=hop_length)
    magnitude = np.abs(S)
    
    # Energy density = magnitude squared
    energy_density = magnitude ** 2
    
    return energy_density.astype(np.float32)


def recommend_corrections(
    violations: np.ndarray,
    energy_density: np.ndarray,
) -> List[dict]:
    """
    Recommend corrections based on phase space analysis.
    
    Args:
        violations: Coherence violation mask
        energy_density: Energy density
        
    Returns:
        List of correction recommendations
    """
    recommendations = []
    
    # Find high-energy violations
    violation_energy = energy_density * violations
    high_violations = violation_energy > np.percentile(energy_density, 90)
    
    if np.any(high_violations):
        # Find frequency bands with most violations
        freq_violations = np.sum(high_violations, axis=1)
        problematic_freqs = np.where(freq_violations > np.mean(freq_violations) * 2)[0]
        
        for freq_idx in problematic_freqs[:5]:  # Top 5
            recommendations.append({
                "type": "phase_correction",
                "frequency_band": int(freq_idx),
                "severity": float(freq_violations[freq_idx] / np.max(freq_violations)),
                "suggestion": "Apply phase correction or all-pass filter",
            })
    
    return recommendations

