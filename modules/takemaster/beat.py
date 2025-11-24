"""
Beat grid utilities for alignment smoothing and segmentation.
"""

from __future__ import annotations

from typing import List, Tuple

import numpy as np
import librosa


def beat_grid(audio: np.ndarray, sr: int, hop_length: int = 512) -> Tuple[np.ndarray, np.ndarray]:
    """
    Compute beat times and map them to frame indices for a given hop_length.
    Returns (beat_times_sec, beat_frame_indices).
    """
    if audio.ndim > 1:
        audio = np.mean(audio, axis=1)
    tempo, beats = librosa.beat.beat_track(y=audio, sr=sr, hop_length=hop_length, tightness=1000)
    beat_times = librosa.frames_to_time(beats, sr=sr, hop_length=hop_length)
    return beat_times.astype(np.float32), beats.astype(np.int32)


def clamp_path_to_beats(path_indices: np.ndarray, beats: np.ndarray, T: int) -> np.ndarray:
    """
    Optional post-processing: snap path change points to closest beat boundaries.
    path_indices: length T best-take indices.
    beats: frame indices of beats.
    T: total frames.
    """
    out = path_indices.copy()
    change_points = np.where(np.diff(out) != 0)[0] + 1
    for cp in change_points:
        # Snap cp to nearest beat
        nearest = int(beats[np.argmin(np.abs(beats - cp))]) if len(beats) > 0 else cp
        if 0 <= nearest < T:
            out[nearest:] = out[cp:]
            out[cp:nearest] = out[cp - 1] if cp - 1 >= 0 else out[cp]
    return out


