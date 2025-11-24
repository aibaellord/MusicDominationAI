"""
Phrase detection for musical phrase-aware switching in multi-take fusion.
Detects phrase boundaries to avoid cuts mid-phrase.
"""

from __future__ import annotations

from typing import List, Tuple

import numpy as np
import librosa


def detect_phrases(
    audio: np.ndarray,
    sr: int,
    hop_length: int = 512,
    min_phrase_length: float = 2.0,
    max_phrase_length: float = 16.0,
) -> np.ndarray:
    """
    Detect phrase boundaries using onset detection and energy changes.
    
    Args:
        audio: Input audio (mono or stereo)
        sr: Sample rate
        hop_length: Hop length for analysis
        min_phrase_length: Minimum phrase length in seconds
        max_phrase_length: Maximum phrase length in seconds
        
    Returns:
        Array of frame indices where phrases start (including frame 0)
    """
    if audio.ndim > 1:
        audio = np.mean(audio, axis=1)

    # Detect onsets
    onsets = librosa.onset.onset_detect(
        y=audio, sr=sr, hop_length=hop_length, units="frames"
    )

    # Compute energy envelope
    frame_length = 2048
    energy = librosa.feature.rms(
        y=audio, frame_length=frame_length, hop_length=hop_length
    )[0]

    # Find significant energy drops (phrase boundaries)
    energy_diff = np.diff(energy)
    energy_drops = np.where(energy_diff < -np.std(energy_diff) * 0.5)[0]

    # Combine onsets and energy drops
    candidates = np.unique(np.concatenate([onsets, energy_drops]))
    candidates = np.sort(candidates)

    # Filter by minimum/maximum phrase length
    min_frames = int(min_phrase_length * sr / hop_length)
    max_frames = int(max_phrase_length * sr / hop_length)

    phrases = [0]  # Always start at frame 0
    last_phrase = 0

    for cand in candidates:
        if cand - last_phrase >= min_frames:
            if cand - last_phrase <= max_frames:
                phrases.append(int(cand))
                last_phrase = cand
            else:
                # Too long, add intermediate phrase
                mid = last_phrase + max_frames
                phrases.append(int(mid))
                last_phrase = mid

    return np.array(phrases, dtype=np.int32)


def clamp_path_to_phrases(
    path_indices: np.ndarray,
    phrase_frames: np.ndarray,
    T: int,
) -> np.ndarray:
    """
    Snap path change points to phrase boundaries.
    
    Args:
        path_indices: Length T array of best-take indices
        phrase_frames: Frame indices where phrases start
        T: Total number of frames
        
    Returns:
        Path with changes only at phrase boundaries
    """
    out = path_indices.copy()
    change_points = np.where(np.diff(out) != 0)[0] + 1

    for cp in change_points:
        # Find nearest phrase boundary
        if len(phrase_frames) > 0:
            nearest_idx = np.argmin(np.abs(phrase_frames - cp))
            nearest = int(phrase_frames[nearest_idx])

            # Only snap if within reasonable distance (e.g., 2 seconds)
            max_shift = 2 * (T // 10)  # Roughly 2 seconds
            if abs(nearest - cp) < max_shift and 0 <= nearest < T:
                # Update path from nearest phrase boundary
                out[nearest:] = out[cp:]
                # Fill gap with previous take
                if nearest > cp:
                    out[cp:nearest] = out[cp - 1] if cp - 1 >= 0 else out[cp]
                elif nearest < cp:
                    # Extend previous take to cp
                    out[nearest:cp] = out[nearest - 1] if nearest - 1 >= 0 else out[nearest]

    return out

