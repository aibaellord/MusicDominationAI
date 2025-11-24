"""
Temporal Entropy Balancer
Measures Shannon entropy across time windows and ensures optimal information flow.
Target entropy ≈ 1.8 bits/sec ± 0.3 (attention sweet zone).
"""

from __future__ import annotations

from typing import List, Optional, Tuple

import numpy as np
from scipy import stats


def compute_shannon_entropy(signal: np.ndarray, bins: int = 256) -> float:
    """
    Compute Shannon entropy of a signal.
    
    Args:
        signal: Input signal
        bins: Number of bins for histogram
        
    Returns:
        Entropy in bits
    """
    # Normalize signal to [0, 1]
    signal_norm = (signal - np.min(signal)) / (np.max(signal) - np.min(signal) + 1e-12)
    
    # Compute histogram
    hist, _ = np.histogram(signal_norm, bins=bins, range=(0, 1))
    hist = hist / (np.sum(hist) + 1e-12)  # Normalize to probabilities
    
    # Compute entropy
    entropy = -np.sum(hist * np.log2(hist + 1e-12))
    return float(entropy)


def compute_energy_entropy(
    audio: np.ndarray,
    sr: int,
    window_size: float = 0.1,  # 100ms windows
) -> np.ndarray:
    """
    Compute energy entropy over time windows.
    
    Args:
        audio: Input audio
        sr: Sample rate
        window_size: Window size in seconds
        
    Returns:
        Entropy values per window (bits)
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    window_samples = int(window_size * sr)
    n_windows = len(mono) // window_samples
    
    entropies = []
    for i in range(n_windows):
        start = i * window_samples
        end = start + window_samples
        window = mono[start:end]
        
        # Compute energy envelope
        energy = np.abs(window)
        
        # Compute entropy of energy
        entropy = compute_shannon_entropy(energy)
        entropies.append(entropy)
    
    return np.array(entropies, dtype=np.float32)


def compute_pitch_entropy(
    audio: np.ndarray,
    sr: int,
    window_size: float = 0.1,
) -> np.ndarray:
    """
    Compute pitch entropy over time windows.
    
    Args:
        audio: Input audio
        sr: Sample rate
        window_size: Window size in seconds
        
    Returns:
        Entropy values per window (bits)
    """
    import librosa
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Extract pitch (f0) using PYIN
    f0, voiced_flag, voiced_probs = librosa.pyin(
        mono,
        fmin=librosa.note_to_hz('C2'),
        fmax=librosa.note_to_hz('C7'),
        sr=sr,
    )
    
    # Fill unvoiced with NaN handling
    f0_clean = np.nan_to_num(f0, nan=0.0)
    
    window_samples = int(window_size * sr)
    hop_samples = window_samples // 2
    n_windows = (len(f0_clean) - window_samples) // hop_samples + 1
    
    entropies = []
    for i in range(n_windows):
        start = i * hop_samples
        end = min(start + window_samples, len(f0_clean))
        window = f0_clean[start:end]
        
        if np.sum(window > 0) > 0:  # Only if there's voiced content
            # Compute entropy of pitch deltas
            deltas = np.diff(window[window > 0])
            if len(deltas) > 1:
                entropy = compute_shannon_entropy(deltas)
                entropies.append(entropy)
            else:
                entropies.append(0.0)
        else:
            entropies.append(0.0)
    
    return np.array(entropies, dtype=np.float32)


def compute_rhythm_entropy(
    audio: np.ndarray,
    sr: int,
    window_size: float = 0.1,
) -> np.ndarray:
    """
    Compute rhythm entropy over time windows.
    
    Args:
        audio: Input audio
        sr: Sample rate
        window_size: Window size in seconds
        
    Returns:
        Entropy values per window (bits)
    """
    import librosa
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Extract onset strength
    onset_frames = librosa.onset.onset_detect(
        y=mono,
        sr=sr,
        units='frames',
    )
    onset_times = librosa.frames_to_time(onset_frames, sr=sr)
    
    # Compute inter-onset intervals (IOI)
    if len(onset_times) > 1:
        ioi = np.diff(onset_times)
    else:
        ioi = np.array([0.5])  # Default
    
    window_samples = int(window_size * sr)
    window_times = np.arange(0, len(mono) / sr, window_size)
    
    entropies = []
    for window_time in window_times:
        # Find IOIs within window
        window_end = window_time + window_size
        mask = (onset_times[:-1] >= window_time) & (onset_times[:-1] < window_end)
        window_ioi = ioi[mask] if len(ioi) > 0 else np.array([0.5])
        
        if len(window_ioi) > 1:
            # Compute entropy of IOI
            entropy = compute_shannon_entropy(window_ioi)
            entropies.append(entropy)
        else:
            entropies.append(0.0)
    
    return np.array(entropies, dtype=np.float32)


def compute_temporal_entropy(
    audio: np.ndarray,
    sr: int,
    window_size: float = 0.1,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Compute temporal entropy across multiple dimensions.
    
    Args:
        audio: Input audio
        sr: Sample rate
        window_size: Window size in seconds
        
    Returns:
        Tuple of (energy_entropy, pitch_entropy, rhythm_entropy, combined_entropy)
    """
    energy_ent = compute_energy_entropy(audio, sr, window_size)
    pitch_ent = compute_pitch_entropy(audio, sr, window_size)
    rhythm_ent = compute_rhythm_entropy(audio, sr, window_size)
    
    # Normalize and combine (weighted average)
    # Normalize each to [0, 1] range (assuming max entropy ~8 bits)
    energy_norm = energy_ent / 8.0
    pitch_norm = pitch_ent / 8.0
    rhythm_norm = rhythm_ent / 8.0
    
    # Combined entropy (bits per second)
    combined = (energy_norm + pitch_norm + rhythm_norm) / 3.0 * 8.0
    
    return energy_ent, pitch_ent, rhythm_ent, combined


def analyze_entropy_balance(
    audio: np.ndarray,
    sr: int,
    target_entropy: float = 1.8,
    tolerance: float = 0.3,
) -> dict:
    """
    Analyze entropy balance and provide feedback.
    
    Args:
        audio: Input audio
        sr: Sample rate
        target_entropy: Target entropy (bits/sec)
        tolerance: Tolerance around target
        
    Returns:
        Dictionary with analysis results and suggestions
    """
    energy_ent, pitch_ent, rhythm_ent, combined = compute_temporal_entropy(audio, sr)
    
    # Compute statistics
    mean_entropy = np.mean(combined)
    std_entropy = np.std(combined)
    min_entropy = np.min(combined)
    max_entropy = np.max(combined)
    
    # Identify sections
    low_entropy_sections = []
    high_entropy_sections = []
    optimal_sections = []
    
    for i, ent in enumerate(combined):
        if ent < target_entropy - tolerance:
            low_entropy_sections.append(i)
        elif ent > target_entropy + tolerance:
            high_entropy_sections.append(i)
        else:
            optimal_sections.append(i)
    
    # Generate suggestions
    suggestions = []
    
    if len(low_entropy_sections) > len(combined) * 0.3:
        suggestions.append("add fill here")  # Too predictable, add variation
        suggestions.append("break pattern now")  # Add rhythmic variation
    
    if len(high_entropy_sections) > len(combined) * 0.3:
        suggestions.append("simplify section")  # Too chaotic, simplify
        suggestions.append("establish pattern")  # Add repetition
    
    if mean_entropy < target_entropy - tolerance:
        suggestions.append("increase variation")  # Overall too predictable
        suggestions.append("add dynamic changes")  # Add energy variation
    
    if mean_entropy > target_entropy + tolerance:
        suggestions.append("reduce complexity")  # Overall too chaotic
        suggestions.append("add repetition")  # Add predictable elements
    
    return {
        "mean_entropy": float(mean_entropy),
        "std_entropy": float(std_entropy),
        "min_entropy": float(min_entropy),
        "max_entropy": float(max_entropy),
        "target_entropy": target_entropy,
        "is_balanced": abs(mean_entropy - target_entropy) <= tolerance,
        "low_entropy_sections": low_entropy_sections,
        "high_entropy_sections": high_entropy_sections,
        "optimal_sections": optimal_sections,
        "suggestions": suggestions,
        "energy_entropy": energy_ent.tolist(),
        "pitch_entropy": pitch_ent.tolist(),
        "rhythm_entropy": rhythm_ent.tolist(),
        "combined_entropy": combined.tolist(),
    }


def balance_entropy(
    audio: np.ndarray,
    sr: int,
    target_entropy: float = 1.8,
    tolerance: float = 0.3,
    strength: float = 0.5,
) -> np.ndarray:
    """
    Automatically balance entropy by adjusting dynamics.
    
    Args:
        audio: Input audio
        sr: Sample rate
        target_entropy: Target entropy (bits/sec)
        tolerance: Tolerance around target
        strength: Adjustment strength (0-1)
        
    Returns:
        Processed audio with balanced entropy
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
        is_mono = False
    else:
        mono = audio
        is_mono = True
    
    # Analyze entropy
    analysis = analyze_entropy_balance(mono, sr, target_entropy, tolerance)
    combined = np.array(analysis["combined_entropy"])
    
    # Compute target adjustments
    window_size = 0.1
    window_samples = int(window_size * sr)
    n_windows = len(combined)
    
    # Create gain envelope
    gain_envelope = np.ones(len(mono), dtype=np.float32)
    
    for i, ent in enumerate(combined):
        start = i * window_samples
        end = min(start + window_samples, len(mono))
        
        if ent < target_entropy - tolerance:
            # Too predictable: add variation (increase dynamics)
            gain = 1.0 + strength * (target_entropy - ent) / target_entropy
            gain_envelope[start:end] *= gain
        elif ent > target_entropy + tolerance:
            # Too chaotic: reduce variation (smooth dynamics)
            gain = 1.0 - strength * (ent - target_entropy) / target_entropy
            gain_envelope[start:end] *= gain
    
    # Smooth envelope
    from scipy import signal
    b, a = signal.butter(3, 0.1, 'low')
    gain_envelope = signal.filtfilt(b, a, gain_envelope)
    
    # Apply gain envelope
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

