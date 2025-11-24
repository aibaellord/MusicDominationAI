"""
Take Fusion utilities: emotion-weighted, quality-weighted, and Viterbi-based segment selection.
"""

from __future__ import annotations

from typing import Dict, List, Tuple

import numpy as np


def emotion_similarity(a: np.ndarray, b: np.ndarray) -> float:
    a = np.asarray(a, dtype=np.float32)
    b = np.asarray(b, dtype=np.float32)
    num = float(np.dot(a, b))
    den = float(np.linalg.norm(a) * np.linalg.norm(b) + 1e-8)
    return max(min(num / den, 1.0), 0.0)


def quality_weighted_fusion(
    takes: Dict[str, Dict[str, np.ndarray]],
    weights: Dict[str, float],
) -> Dict[str, np.ndarray]:
    """
    Fuse scalar features (e.g., f0, rms) across takes using provided weights.
    """
    fused: Dict[str, np.ndarray] = {}
    # Assume all takes contain same keys with time-aligned arrays
    keys = [k for k in takes[next(iter(takes))].keys() if isinstance(takes[next(iter(takes))][k], np.ndarray)]
    for key in keys:
        acc = None
        wsum = 0.0
        for take_id, feats in takes.items():
            w = float(weights.get(take_id, 1.0))
            v = feats[key]
            if acc is None:
                acc = w * v
            else:
                acc = acc + w * v
            wsum += w
        if acc is not None and wsum > 0:
            fused[key] = acc / wsum
    return fused


def emotion_weighted_fusion(
    takes: Dict[str, Dict[str, np.ndarray]],
    take_emotions: Dict[str, np.ndarray],
    target_emotion: np.ndarray,
) -> Dict[str, np.ndarray]:
    """
    Weight takes by emotion similarity to the target.
    """
    weights: Dict[str, float] = {}
    for take_id, emo in take_emotions.items():
        weights[take_id] = 1e-6 + emotion_similarity(emo, target_emotion)
    # Normalize
    s = sum(weights.values())
    for k in weights:
        weights[k] /= s
    return quality_weighted_fusion(takes, weights)


def viterbi_optimal_segments(
    segment_scores: np.ndarray,
) -> List[int]:
    """
    Viterbi decoding to choose optimal segment index per time step.
    segment_scores: shape (T, N) where N=number of takes, higher is better.
    Returns best path of length T with indices in [0..N-1].
    """
    T, N = segment_scores.shape
    logp = np.log(np.maximum(segment_scores, 1e-8))
    dp = np.full((T, N), -np.inf, dtype=np.float64)
    bt = np.zeros((T, N), dtype=np.int32)
    dp[0] = logp[0]
    for t in range(1, T):
        for n in range(N):
            prev = dp[t - 1]  # shape (N,)
            best_prev = np.argmax(prev)
            dp[t, n] = logp[t, n] + prev[best_prev]
            bt[t, n] = int(best_prev)
    path = np.zeros(T, dtype=np.int32)
    path[-1] = int(np.argmax(dp[-1]))
    for t in range(T - 2, -1, -1):
        path[t] = bt[t + 1, path[t + 1]]
    return path.tolist()


