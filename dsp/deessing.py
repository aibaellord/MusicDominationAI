"""
Intelligent De-essing
Advanced sibilance reduction with frequency-dependent threshold adaptation.
"""

from __future__ import annotations

from typing import Optional
import numpy as np
from scipy import signal
import librosa


def detect_sibilance(
    audio: np.ndarray,
    sr: int,
    sibilance_range: tuple = (3000.0, 10000.0),
    frame_length: int = 2048,
    hop_length: int = 512,
) -> np.ndarray:
    """
    Detect sibilance regions in audio.
    
    Args:
        audio: Input audio
        sr: Sample rate
        sibilance_range: Frequency range for sibilance (Hz)
        frame_length: FFT frame length
        hop_length: Hop length
        
    Returns:
        Sibilance detection mask (0-1) per frame
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute STFT
    S = librosa.stft(mono, n_fft=frame_length, hop_length=hop_length)
    magnitude = np.abs(S)
    freqs = librosa.fft_frequencies(sr=sr, n_fft=frame_length)
    
    # Find sibilance frequency range
    sib_mask = (freqs >= sibilance_range[0]) & (freqs <= sibilance_range[1])
    
    # Compute sibilance energy per frame
    sib_energy = np.sum(magnitude[sib_mask, :], axis=0)
    
    # Compute total energy
    total_energy = np.sum(magnitude, axis=0)
    
    # Sibilance ratio
    sib_ratio = sib_energy / (total_energy + 1e-10)
    
    # Normalize to 0-1
    sib_ratio_norm = (sib_ratio - np.min(sib_ratio)) / (np.max(sib_ratio) - np.min(sib_ratio) + 1e-10)
    
    return sib_ratio_norm.astype(np.float32)


def deess_dynamic_eq(
    audio: np.ndarray,
    sr: int,
    threshold: float = 0.3,
    ratio: float = 3.0,
    attack_ms: float = 0.5,
    release_ms: float = 10.0,
    center_freq: float = 6000.0,
    q: float = 2.0,
) -> np.ndarray:
    """
    De-essing using dynamic EQ with fast attack.
    
    Args:
        audio: Input audio
        sr: Sample rate
        threshold: Sibilance detection threshold (0-1)
        ratio: Compression ratio for sibilance reduction
        attack_ms: Attack time in milliseconds
        release_ms: Release time in milliseconds
        center_freq: Center frequency for de-essing (Hz)
        q: Q factor for EQ band
        
    Returns:
        De-essed audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Detect sibilance
    sib_mask = detect_sibilance(audio, sr)
    
    # Convert mask to per-sample
    hop_length = 512
    sib_mask_samples = np.repeat(sib_mask, hop_length)[:len(mono)]
    if len(sib_mask_samples) < len(mono):
        sib_mask_samples = np.pad(sib_mask_samples, (0, len(mono) - len(sib_mask_samples)), mode='edge')
    
    # Envelope follower for gain reduction
    attack_samples = int(attack_ms * sr / 1000.0)
    release_samples = int(release_ms * sr / 1000.0)
    
    gain_reduction = np.ones(len(mono), dtype=np.float32)
    current_gain = 1.0
    
    for i in range(len(mono)):
        sib_level = sib_mask_samples[i]
        
        if sib_level > threshold:
            # Sibilance detected: reduce gain
            target_gain = 1.0 / ratio
            if target_gain < current_gain:
                # Attack phase
                alpha = 1.0 / max(attack_samples, 1)
                current_gain = current_gain + (target_gain - current_gain) * alpha
            else:
                # Release phase
                alpha = 1.0 / max(release_samples, 1)
                current_gain = current_gain + (target_gain - current_gain) * alpha
        else:
            # No sibilance: release
            alpha = 1.0 / max(release_samples, 1)
            current_gain = current_gain + (1.0 - current_gain) * alpha
        
        gain_reduction[i] = current_gain
    
    # Apply gain reduction to sibilance frequency band
    # Create band-pass filter for sibilance range
    sos_bp = signal.butter(4, [center_freq * 0.7, center_freq * 1.3], btype='bandpass', fs=sr, output='sos')
    sib_band = signal.sosfilt(sos_bp, mono)
    
    # Apply gain reduction to band
    sib_band_reduced = sib_band * gain_reduction
    
    # Mix back
    audio_clean = mono + (sib_band_reduced - sib_band)
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        audio_clean = np.stack([audio_clean] * audio.shape[1], axis=1)
    
    return audio_clean.astype(np.float32)


def deess_multiband(
    audio: np.ndarray,
    sr: int,
    bands: list = [(3000.0, 5000.0), (5000.0, 8000.0), (8000.0, 12000.0)],
    threshold: float = 0.3,
    ratio: float = 3.0,
) -> np.ndarray:
    """
    Multi-band de-essing for complex signals.
    
    Args:
        audio: Input audio
        sr: Sample rate
        bands: List of (low_freq, high_freq) tuples for de-essing bands
        threshold: Detection threshold
        ratio: Compression ratio
        
    Returns:
        De-essed audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    audio_processed = mono.copy()
    
    # Process each band
    for low_freq, high_freq in bands:
        center = (low_freq + high_freq) / 2.0
        q = center / (high_freq - low_freq)
        
        audio_processed = deess_dynamic_eq(
            audio_processed,
            sr,
            threshold=threshold,
            ratio=ratio,
            center_freq=center,
            q=q,
        )
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        audio_processed = np.stack([audio_processed] * audio.shape[1], axis=1)
    
    return audio_processed.astype(np.float32)


def adaptive_deess(
    audio: np.ndarray,
    sr: int,
    aggressiveness: float = 0.5,
) -> np.ndarray:
    """
    Adaptive de-essing that automatically adjusts parameters.
    
    Args:
        audio: Input audio
        sr: Sample rate
        aggressiveness: How aggressive (0.0-1.0)
        
    Returns:
        De-essed audio
    """
    # Analyze sibilance level
    sib_mask = detect_sibilance(audio, sr)
    avg_sibilance = np.mean(sib_mask)
    
    # Adjust parameters based on sibilance level
    if avg_sibilance > 0.5:
        # High sibilance: use multi-band
        return deess_multiband(audio, sr, threshold=0.2 + 0.3 * aggressiveness, ratio=2.0 + 3.0 * aggressiveness)
    else:
        # Low sibilance: use single-band
        return deess_dynamic_eq(
            audio, sr,
            threshold=0.3 + 0.2 * aggressiveness,
            ratio=2.0 + 2.0 * aggressiveness,
        )

