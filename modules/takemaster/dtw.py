"""
Dynamic Time Warping (DTW) utilities for take alignment.
"""

from __future__ import annotations

from typing import Tuple, Optional, Dict

import numpy as np
import librosa


def dtw_distance(a: np.ndarray, b: np.ndarray) -> Tuple[float, np.ndarray]:
    """
    Compute DTW distance and path between two 1D feature sequences.
    Returns (distance, path_indices [2 x L]).
    """
    a = np.asarray(a, dtype=np.float32)
    b = np.asarray(b, dtype=np.float32)
    n, m = len(a), len(b)
    D = np.full((n + 1, m + 1), np.inf, dtype=np.float64)
    D[0, 0] = 0.0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost = abs(float(a[i - 1]) - float(b[j - 1]))
            D[i, j] = cost + min(D[i - 1, j], D[i, j - 1], D[i - 1, j - 1])
    # Backtrack
    i, j = n, m
    path = []
    while i > 0 and j > 0:
        path.append((i - 1, j - 1))
        step = np.argmin([D[i - 1, j], D[i, j - 1], D[i - 1, j - 1]])
        if step == 0:
            i -= 1
        elif step == 1:
            j -= 1
        else:
            i -= 1
            j -= 1
    path.reverse()
    path_arr = np.array(path, dtype=np.int32).T  # shape (2, L)
    return float(D[n, m]), path_arr


def _z(x: np.ndarray) -> np.ndarray:
    x = x.astype(np.float32)
    mu = float(np.mean(x))
    sd = float(np.std(x) + 1e-8)
    return (x - mu) / sd


def hybrid_dtw_cost(
    y_a: np.ndarray,
    y_b: np.ndarray,
    sr: int,
    hop_length: int = 512,
    w_energy: float = 0.4,
    w_chroma: float = 0.4,
    w_onset: float = 0.2,
) -> Tuple[float, np.ndarray]:
    """
    Beat-agnostic hybrid DTW using energy, chroma, and onset strength distances.
    Returns (distance, path_indices [2 x L]).
    """
    if y_a.ndim > 1:
        y_a = np.mean(y_a, axis=1)
    if y_b.ndim > 1:
        y_b = np.mean(y_b, axis=1)
    # Features
    chroma_a = librosa.feature.chroma_stft(y=y_a, sr=sr, hop_length=hop_length)
    chroma_b = librosa.feature.chroma_stft(y=y_b, sr=sr, hop_length=hop_length)
    onset_a = librosa.onset.onset_strength(y=y_a, sr=sr, hop_length=hop_length)
    onset_b = librosa.onset.onset_strength(y=y_b, sr=sr, hop_length=hop_length)
    rms_a = librosa.feature.rms(y=y_a, hop_length=hop_length)[0]
    rms_b = librosa.feature.rms(y=y_b, hop_length=hop_length)[0]
    # Normalize
    chroma_a = _z(chroma_a)
    chroma_b = _z(chroma_b)
    onset_a = _z(onset_a)
    onset_b = _z(onset_b)
    rms_a = _z(rms_a)
    rms_b = _z(rms_b)
    # Distance matrices
    # Chroma cosine distance
    Ca = chroma_a.T  # (Ta, 12)
    Cb = chroma_b.T  # (Tb, 12)
    Ca_norm = Ca / (np.linalg.norm(Ca, axis=1, keepdims=True) + 1e-8)
    Cb_norm = Cb / (np.linalg.norm(Cb, axis=1, keepdims=True) + 1e-8)
    chroma_sim = Ca_norm @ Cb_norm.T  # cosine similarity
    D_chroma = 1.0 - chroma_sim
    # Onset L2
    Da = onset_a[:, None]
    Db = onset_b[None, :]
    D_onset = np.abs(Da - Db)
    # Energy L2
    Ea = rms_a[:, None]
    Eb = rms_b[None, :]
    D_energy = np.abs(Ea - Eb)
    # Weighted sum cost
    D = w_chroma * D_chroma + w_onset * D_onset + w_energy * D_energy
    # Standard DTW on D
    n, m = D.shape
    Acc = np.full((n + 1, m + 1), np.inf, dtype=np.float64)
    Acc[0, 0] = 0.0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            Acc[i, j] = D[i - 1, j - 1] + min(Acc[i - 1, j], Acc[i, j - 1], Acc[i - 1, j - 1])
    # Backtrack
    i, j = n, m
    path = []
    while i > 0 and j > 0:
        path.append((i - 1, j - 1))
        step = np.argmin([Acc[i - 1, j], Acc[i, j - 1], Acc[i - 1, j - 1]])
        if step == 0:
            i -= 1
        elif step == 1:
            j -= 1
        else:
            i -= 1
            j -= 1
    path.reverse()
    path_arr = np.array(path, dtype=np.int32).T
    return float(Acc[n, m]), path_arr


