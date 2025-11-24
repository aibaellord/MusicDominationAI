"""
TakeMaster Service
Multi-take analysis, alignment (DTW), and fusion orchestration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np

from modules.takemaster.dtw import dtw_distance
from modules.takemaster.fusion import (
    emotion_weighted_fusion,
    quality_weighted_fusion,
    viterbi_optimal_segments,
)
from modules.takemaster.dtw import hybrid_dtw_cost
from modules.takemaster.beat import beat_grid, clamp_path_to_beats
from modules.takemaster.crossfade import onset_protected_crossfade
from modules.takemaster.phrase import detect_phrases, clamp_path_to_phrases


def align_takes_by_dtw(feature_series: Dict[str, np.ndarray]) -> Dict[str, np.ndarray]:
    """
    Align multiple takes (1D feature per take) to a reference using DTW.
    """
    if not feature_series:
        return {}
    take_ids = list(feature_series.keys())
    ref_id = take_ids[0]
    ref = feature_series[ref_id]
    aligned: Dict[str, np.ndarray] = {ref_id: ref}
    for tid in take_ids[1:]:
        dist, path = dtw_distance(ref, feature_series[tid])
        # Resample the other take along the DTW path to align with ref
        idx_ref, idx_other = path
        other = feature_series[tid]
        aligned_other = np.zeros_like(ref, dtype=np.float32)
        # Map each ref index to closest other index along path
        last_j = 0
        for i in range(len(ref)):
            # find path rows where idx_ref == i
            matches = np.where(idx_ref == i)[0]
            if len(matches) > 0:
                j = int(np.mean(idx_other[matches]))
                last_j = j
            else:
                j = last_j
            j = np.clip(j, 0, len(other) - 1)
            aligned_other[i] = other[j]
        aligned[tid] = aligned_other
    return aligned


def fuse_takes(
    take_features: Dict[str, Dict[str, np.ndarray]],
    take_quality: Dict[str, float],
    take_emotions: Dict[str, np.ndarray],
    target_emotion: Optional[np.ndarray] = None,
) -> Dict[str, np.ndarray]:
    """
    Fuse time-aligned per-take features into a single unified feature set.
    """
    # Extract single series to align on (e.g., rms)
    series = {tid: feats.get("rms", np.zeros(1, dtype=np.float32)) for tid, feats in take_features.items()}
    aligned_series = align_takes_by_dtw(series)

    # Align all features using the mapping derived from rms (simplification)
    aligned_features: Dict[str, Dict[str, np.ndarray]] = {}
    ref_len = len(next(iter(aligned_series.values())))
    for tid, feats in take_features.items():
        aligned_features[tid] = {}
        for k, v in feats.items():
            if not isinstance(v, np.ndarray):
                continue
            if v.ndim != 1:
                # Reduce to mono or take first axis for simplicity
                seq = v if v.ndim == 1 else v[0]
            else:
                seq = v
            # Stretch/compress to ref_len
            if len(seq) == ref_len:
                aligned_features[tid][k] = seq
            else:
                # Linear resample
                x_old = np.linspace(0.0, 1.0, len(seq))
                x_new = np.linspace(0.0, 1.0, ref_len)
                aligned_features[tid][k] = np.interp(x_new, x_old, seq).astype(np.float32)

    # Compute weights
    if target_emotion is not None:
        # Emotion-weighted fusion
        return emotion_weighted_fusion(aligned_features, take_emotions, target_emotion)
    else:
        # Quality-weighted fusion
        w = {tid: max(float(q), 1e-6) for tid, q in take_quality.items()}
        s = sum(w.values())
        for k in w:
            w[k] /= s
        return quality_weighted_fusion(aligned_features, w)


def fuse_audio_from_takes(
    take_audio: Dict[str, np.ndarray],
    take_features: Dict[str, Dict[str, np.ndarray]],
    sr: int,
    hop_length: int = 512,
    target_emotion: Optional[np.ndarray] = None,
    crossfade_ms: float = 20.0,
    beat_snap: bool = True,
    phrase_aware: bool = True,
) -> np.ndarray:
    """
    Create a fused audio track from multiple takes using beat-aware DTW and Viterbi selection.
    Enhanced with phrase-aware switching and onset-protected crossfades.
    
    Steps:
      1) Choose a reference take (first key).
      2) Hybrid DTW to align other takes to reference (audio content).
      3) Build per-frame scores (quality/emotion).
      4) Viterbi to choose best take per frame.
      5) Apply phrase-aware snapping (if enabled).
      6) Stitch audio using onset-protected phase-aligned crossfades.
    """
    if not take_audio:
        return np.zeros(0, dtype=np.float32)
    take_ids = list(take_audio.keys())
    ref_id = take_ids[0]
    ref_audio = take_audio[ref_id]
    # Compute beat grid (optional)
    beat_times, beat_frames = beat_grid(ref_audio, sr, hop_length=hop_length)
    # Detect phrases (if phrase-aware)
    phrase_frames = None
    if phrase_aware:
        phrase_frames = detect_phrases(ref_audio, sr, hop_length=hop_length)
    
    # Alignment paths (for now we resample features to ref frames, audio stitching is local)
    # Build per-frame scores
    T = int(np.ceil(len(ref_audio) / hop_length))
    # quality and emotion vectors
    quality = {}
    emotions = {}
    for tid, feats in take_features.items():
        quality[tid] = float(feats.get("quality_score", 0.5))
        emo = feats.get("emotion_seed")
        if isinstance(emo, np.ndarray):
            emotions[tid] = emo.astype(np.float32)
        else:
            try:
                emotions[tid] = np.array(emo, dtype=np.float32)
            except Exception:
                emotions[tid] = np.array([0.5, 0.5, 0.5, 0.5], dtype=np.float32)
    # Build score matrix (T x N)
    N = len(take_ids)
    scores = np.zeros((T, N), dtype=np.float32)
    for n, tid in enumerate(take_ids):
        base = quality.get(tid, 0.5)
        if target_emotion is not None and tid in emotions:
            # cosine similarity to target
            a = emotions[tid] / (np.linalg.norm(emotions[tid]) + 1e-8)
            b = np.asarray(target_emotion, dtype=np.float32)
            b = b / (np.linalg.norm(b) + 1e-8)
            sim = float(np.dot(a, b))
            score = 0.5 * base + 0.5 * (0.5 * (sim + 1.0))  # map sim [-1,1] => [0,1]
        else:
            score = base
        scores[:, n] = score
    # Viterbi selection
    path = np.array(viterbi_optimal_segments(scores), dtype=np.int32)
    if beat_snap:
        path = clamp_path_to_beats(path, beat_frames, T)
    if phrase_aware and phrase_frames is not None:
        path = clamp_path_to_phrases(path, phrase_frames, T)
    
    # Stitch audio frames with onset-protected crossfades
    fade_len = int((crossfade_ms * 1e-3) * sr)
    # Seed with first frame segment from chosen take
    current_take = take_ids[path[0]]
    # Extract initial chunk (one hop for seed)
    start = 0
    end = hop_length
    out = take_audio[current_take][start:end].astype(np.float32)
    for t in range(1, T):
        next_take = take_ids[path[t]]
        seg_start = t * hop_length
        seg_end = seg_start + hop_length
        seg = take_audio[next_take][seg_start:seg_end].astype(np.float32)
        if len(seg) == 0:
            continue
        if next_take == current_take:
            # Same take: append with no crossfade
            out = np.concatenate([out, seg], axis=0)
        else:
            # Different take: onset-protected phase-aligned crossfade
            out = onset_protected_crossfade(
                out, seg, fade_len=fade_len, max_shift=fade_len // 2, sr=sr
            )
            current_take = next_take
    return out


