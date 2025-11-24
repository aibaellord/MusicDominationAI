"""
Crossfade utilities for phase-aligned overlap-add stitching with onset protection.
"""

from __future__ import annotations

from typing import Tuple

import numpy as np
import librosa


def hann_window(n: int) -> np.ndarray:
    return 0.5 * (1.0 - np.cos(2.0 * np.pi * np.arange(n) / max(n - 1, 1))).astype(np.float32)


def detect_onsets(audio: np.ndarray, sr: int, hop_length: int = 512) -> np.ndarray:
    """
    Detect onset frames in audio.
    
    Args:
        audio: Input audio (mono or stereo)
        sr: Sample rate
        hop_length: Hop length for analysis
        
    Returns:
        Array of sample indices where onsets occur
    """
    if audio.ndim > 1:
        audio = np.mean(audio, axis=1)

    onset_frames = librosa.onset.onset_detect(
        y=audio, sr=sr, hop_length=hop_length, units="samples"
    )
    return onset_frames.astype(np.int32)


def overlap_add(a: np.ndarray, b: np.ndarray, fade_len: int) -> np.ndarray:
    """
    Crossfade tail of a with head of b using Hann windows.
    """
    fade_len = int(max(1, fade_len))
    a_len = len(a)
    b_len = len(b)
    out = np.zeros(a_len + b_len - fade_len, dtype=np.float32)
    # Copy a up to fade start
    out[: a_len - fade_len] = a[: a_len - fade_len]
    fade = hann_window(2 * fade_len)
    a_win = fade[:fade_len]
    b_win = fade[fade_len:]
    # Overlap
    out[a_len - fade_len : a_len] += a[a_len - fade_len :] * a_win
    out[a_len - fade_len : a_len] += b[:fade_len] * b_win
    # Copy remainder of b
    out[a_len:] = b[fade_len:]
    return out


def phase_align(a: np.ndarray, b: np.ndarray, max_shift: int = 256) -> int:
    """
    Estimate small shift for phase alignment via cross-correlation.
    Returns shift in samples for b relative to a (positive => delay b).
    """
    max_shift = int(max(1, max_shift))
    # Use last window of a and first window of b
    w = min(max_shift * 4, len(a), len(b))
    if w < 8:
        return 0
    a_seg = a[-w:]
    b_seg = b[:w]
    corr = np.correlate(a_seg, b_seg, mode="full")
    shift = int(np.argmax(corr) - (w - 1))
    shift = int(np.clip(shift, -max_shift, max_shift))
    return shift


def onset_protected_crossfade(
    a: np.ndarray,
    b: np.ndarray,
    fade_len: int = 1024,
    max_shift: int = 256,
    sr: int = 44100,
    onset_protection_ms: float = 50.0,
) -> np.ndarray:
    """
    Phase-aligned crossfade with onset protection.
    If an onset is detected near the crossfade region, adjust fade length or position.
    
    Args:
        a: First audio segment
        b: Second audio segment
        fade_len: Default fade length in samples
        max_shift: Maximum phase alignment shift
        sr: Sample rate
        onset_protection_ms: Protection window in milliseconds (avoid crossfading during onsets)
        
    Returns:
        Crossfaded audio
    """
    # Detect onsets in crossfade region
    protection_samples = int(onset_protection_ms * sr / 1000.0)
    
    # Check for onsets in b near the start
    b_start_region = b[:min(len(b), fade_len + protection_samples)]
    onsets_b = detect_onsets(b_start_region, sr)
    
    # Adjust fade if onset detected
    if len(onsets_b) > 0:
        first_onset = int(onsets_b[0])
        if first_onset < fade_len:
            # Onset too close to start, reduce fade or shift it
            # Option 1: Reduce fade length
            fade_len = max(int(first_onset * 0.5), fade_len // 4)
            # Option 2: Or shift fade to after onset
            # For now, we'll use reduced fade
        elif first_onset < fade_len + protection_samples:
            # Onset in protection zone, extend fade to avoid it
            fade_len = min(int(first_onset + protection_samples), len(b) // 2)
    
    # Phase align
    shift = phase_align(a, b, max_shift=max_shift)
    if shift > 0:
        b_shifted = np.concatenate([np.zeros(shift, dtype=np.float32), b])
    elif shift < 0:
        b_shifted = b[abs(shift) :]
    else:
        b_shifted = b
    
    return overlap_add(a, b_shifted, fade_len=fade_len)


def phase_aligned_crossfade(
    a: np.ndarray, b: np.ndarray, fade_len: int = 1024, max_shift: int = 256
) -> np.ndarray:
    """
    Phase align b to a and crossfade (legacy function, calls onset-protected version).
    """
    return onset_protected_crossfade(a, b, fade_len=fade_len, max_shift=max_shift)
