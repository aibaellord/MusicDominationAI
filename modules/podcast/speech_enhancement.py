"""
Podcast Enhancement - Speech Clarity
Advanced speech enhancement for podcast and voice content.
"""

from __future__ import annotations

from typing import Optional, Dict, Any
import numpy as np
from scipy import signal
import librosa

from dsp.deessing import adaptive_deess
from dsp.eq import apply_parametric_eq


def enhance_speech_clarity(
    audio: np.ndarray,
    sr: int,
    aggressiveness: float = 0.5,
    deess: bool = True,
    formant_enhance: bool = True,
) -> np.ndarray:
    """
    Enhance speech clarity with formant enhancement and de-essing.
    
    Args:
        audio: Input audio
        sr: Sample rate
        aggressiveness: Enhancement strength (0.0-1.0)
        deess: Enable de-essing
        formant_enhance: Enable formant enhancement
        
    Returns:
        Enhanced speech
    """
    enhanced = audio.copy()
    
    # 1. De-essing
    if deess:
        enhanced = adaptive_deess(enhanced, sr, aggressiveness=aggressiveness)
    
    # 2. Formant enhancement (boost speech frequencies)
    if formant_enhance:
        # Speech formants: ~500Hz, ~1500Hz, ~2500Hz, ~3500Hz
        formant_freqs = [500.0, 1500.0, 2500.0, 3500.0]
        eq_bands = []
        
        for freq in formant_freqs:
            eq_bands.append({
                "f0": freq,
                "q": 2.0,
                "gain_db": 2.0 * aggressiveness,  # Boost formants
            })
        
        enhanced = apply_parametric_eq(enhanced, sr, eq_bands)
    
    # 3. High-frequency presence
    eq_bands = [{
        "f0": 8000.0,
        "q": 0.7,
        "gain_db": 1.5 * aggressiveness,
    }]
    enhanced = apply_parametric_eq(enhanced, sr, eq_bands)
    
    return enhanced.astype(np.float32)


def speech_gate(
    audio: np.ndarray,
    sr: int,
    threshold_db: float = -40.0,
    attack_ms: float = 1.0,
    release_ms: float = 100.0,
    hold_ms: float = 10.0,
) -> np.ndarray:
    """
    Noise gate for speech (removes background noise between words).
    
    Args:
        audio: Input audio
        sr: Sample rate
        threshold_db: Gate threshold
        attack_ms: Attack time
        release_ms: Release time
        hold_ms: Hold time before closing
        
    Returns:
        Gated audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    threshold = 10.0 ** (threshold_db / 20.0)
    
    # Compute envelope
    frame_length = int(0.01 * sr)  # 10ms frames
    envelope = []
    for i in range(0, len(mono), frame_length):
        frame = mono[i:i + frame_length]
        rms = np.sqrt(np.mean(frame ** 2))
        envelope.append(rms)
    
    envelope = np.array(envelope)
    
    # Gate logic
    gate_state = np.zeros(len(envelope), dtype=bool)
    gate_open = False
    hold_counter = 0
    
    attack_samples = int(attack_ms * sr / 1000.0)
    release_samples = int(release_ms * sr / 1000.0)
    hold_samples = int(hold_ms * sr / 1000.0)
    
    for i in range(len(envelope)):
        if envelope[i] > threshold:
            gate_open = True
            hold_counter = 0
        else:
            hold_counter += frame_length
            if hold_counter > hold_samples:
                gate_open = False
        
        gate_state[i] = gate_open
    
    # Apply gate with smoothing
    gate_gain = np.ones(len(mono), dtype=np.float32)
    current_gain = 0.0
    
    for i in range(len(envelope)):
        frame_start = i * frame_length
        frame_end = min((i + 1) * frame_length, len(mono))
        
        target_gain = 1.0 if gate_state[i] else 0.0
        
        # Smooth transitions
        if target_gain > current_gain:
            # Attack
            alpha = 1.0 / max(attack_samples, 1)
        else:
            # Release
            alpha = 1.0 / max(release_samples, 1)
        
        for j in range(frame_start, frame_end):
            current_gain = current_gain + (target_gain - current_gain) * alpha
            gate_gain[j] = current_gain
    
    gated = mono * gate_gain
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        gated = np.stack([gated] * audio.shape[1], axis=1)
    
    return gated.astype(np.float32)


def speech_leveling(
    audio: np.ndarray,
    sr: int,
    target_lufs: float = -19.0,
    window_ms: float = 400.0,
) -> np.ndarray:
    """
    Automatic leveling for consistent speech levels.
    
    Args:
        audio: Input audio
        sr: Sample rate
        target_lufs: Target loudness
        window_ms: Analysis window size
        
    Returns:
        Leveled audio
    """
    from dsp.psychoacoustics import lufs_momentary
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute momentary LUFS
    window_samples = int(window_ms * sr / 1000.0)
    num_windows = len(mono) // window_samples
    
    gain_adjustments = np.ones(len(mono), dtype=np.float32)
    
    for i in range(num_windows):
        start = i * window_samples
        end = start + window_samples
        segment = mono[start:end]
        
        # Measure LUFS
        lufs = lufs_momentary(segment, sr)
        
        if lufs is not None:
            # Compute required gain
            gain_db = target_lufs - lufs
            gain_linear = 10.0 ** (gain_db / 20.0)
            
            # Apply to segment
            gain_adjustments[start:end] = gain_linear
    
    leveled = mono * gain_adjustments
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        leveled = np.stack([leveled] * audio.shape[1], axis=1)
    
    return leveled.astype(np.float32)


def enhance_podcast(
    audio: np.ndarray,
    sr: int,
    clarity: float = 0.7,
    leveling: bool = True,
    gating: bool = True,
    target_lufs: float = -19.0,
) -> np.ndarray:
    """
    Complete podcast enhancement pipeline.
    
    Args:
        audio: Input audio
        sr: Sample rate
        clarity: Clarity enhancement (0.0-1.0)
        leveling: Enable automatic leveling
        gating: Enable noise gating
        target_lufs: Target loudness for leveling
        
    Returns:
        Enhanced podcast audio
    """
    enhanced = audio.copy()
    
    # 1. Speech clarity
    enhanced = enhance_speech_clarity(enhanced, sr, aggressiveness=clarity)
    
    # 2. Noise gating
    if gating:
        enhanced = speech_gate(enhanced, sr, threshold_db=-40.0)
    
    # 3. Leveling
    if leveling:
        enhanced = speech_leveling(enhanced, sr, target_lufs=target_lufs)
    
    return enhanced.astype(np.float32)

