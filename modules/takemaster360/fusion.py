"""
Module 1.10: Viterbi Fusion Engine
Dynamic programming comping with transition cost optimization
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple
import numpy as np
import logging

from modules.takemaster.fusion import viterbi_optimal_segments

logger = logging.getLogger(__name__)


class ViterbiFusionEngine:
    """
    Viterbi-based fusion engine with transition cost optimization.
    """
    
    def __init__(
        self,
        w_timbre: float = 0.35,
        w_timing: float = 0.25,
        w_pitch: float = 0.2,
        w_emotion: float = 0.2,
    ):
        """
        Initialize with transition cost weights.
        
        Args:
            w_timbre: Timbre transition weight
            w_timing: Timing transition weight
            w_pitch: Pitch transition weight
            w_emotion: Emotion transition weight
        """
        self.w_timbre = w_timbre
        self.w_timing = w_timing
        self.w_pitch = w_pitch
        self.w_emotion = w_emotion
    
    def fuse_takes(
        self,
        take_features: Dict[str, Dict[str, np.ndarray]],
        take_quality: Dict[str, float],
        take_emotions: Dict[str, np.ndarray],
        target_emotion: Optional[np.ndarray] = None,
        hop_length: int = 512,
    ) -> Tuple[np.ndarray, Dict[str, any]]:
        """
        Fuse takes using Viterbi algorithm with transition costs.
        
        Returns:
            (optimal_path, metadata)
        """
        # Build score matrix
        take_ids = list(take_features.keys())
        T = self._get_temporal_length(take_features)
        N = len(take_ids)
        
        # Frame-level scores
        scores = np.zeros((T, N), dtype=np.float32)
        
        for t in range(T):
            for n, tid in enumerate(take_ids):
                # Quality score
                quality = take_quality.get(tid, 0.5)
                
                # Emotion score (if target provided)
                emotion_score = 0.5
                if target_emotion is not None and tid in take_emotions:
                    emotion = take_emotions[tid]
                    emotion_score = self._emotion_similarity(emotion, target_emotion)
                
                # Combined score
                scores[t, n] = 0.6 * quality + 0.4 * emotion_score
        
        # Compute transition costs
        transition_costs = self._compute_transition_costs(
            take_features,
            take_ids,
            T,
        )
        
        # Viterbi with transition costs
        path = self._viterbi_with_transitions(scores, transition_costs)
        
        metadata = {
            'path': path.tolist(),
            'take_ids': take_ids,
            'scores': scores.tolist(),
            'transition_costs': transition_costs.tolist() if isinstance(transition_costs, np.ndarray) else transition_costs,
        }
        
        return path, metadata
    
    def _get_temporal_length(
        self,
        take_features: Dict[str, Dict[str, np.ndarray]],
    ) -> int:
        """Get temporal length from features"""
        for feats in take_features.values():
            for key, value in feats.items():
                if isinstance(value, np.ndarray) and value.ndim == 1:
                    return len(value)
        return 1000  # Default
    
    def _emotion_similarity(
        self,
        a: np.ndarray,
        b: np.ndarray,
    ) -> float:
        """Compute emotion similarity"""
        a_norm = a / (np.linalg.norm(a) + 1e-8)
        b_norm = b / (np.linalg.norm(b) + 1e-8)
        return float(np.dot(a_norm, b_norm))
    
    def _compute_transition_costs(
        self,
        take_features: Dict[str, Dict[str, np.ndarray]],
        take_ids: List[str],
        T: int,
    ) -> np.ndarray:
        """Compute transition costs between takes"""
        N = len(take_ids)
        costs = np.zeros((T - 1, N, N), dtype=np.float32)
        
        for t in range(T - 1):
            for i, tid_i in enumerate(take_ids):
                for j, tid_j in enumerate(take_ids):
                    if i == j:
                        cost = 0.0  # No cost for staying in same take
                    else:
                        # Compute transition cost
                        cost = self._compute_transition_cost(
                            take_features[tid_i],
                            take_features[tid_j],
                            t,
                        )
                    costs[t, i, j] = cost
        
        return costs
    
    def _compute_transition_cost(
        self,
        feats_i: Dict[str, np.ndarray],
        feats_j: Dict[str, np.ndarray],
        t: int,
    ) -> float:
        """Compute cost of transitioning from take i to take j at time t"""
        cost = 0.0
        
        # Timbre cost (spectral features)
        if 'spectral_centroid' in feats_i and 'spectral_centroid' in feats_j:
            centroid_i = feats_i['spectral_centroid'][min(t, len(feats_i['spectral_centroid']) - 1)]
            centroid_j = feats_j['spectral_centroid'][min(t, len(feats_j['spectral_centroid']) - 1)]
            timbre_cost = abs(centroid_i - centroid_j) / 2000.0  # Normalize
            cost += self.w_timbre * timbre_cost
        
        # Timing cost (RMS/energy)
        if 'rms' in feats_i and 'rms' in feats_j:
            rms_i = feats_i['rms'][min(t, len(feats_i['rms']) - 1)]
            rms_j = feats_j['rms'][min(t, len(feats_j['rms']) - 1)]
            timing_cost = abs(rms_i - rms_j) / 0.5  # Normalize
            cost += self.w_timing * timing_cost
        
        # Pitch cost (if available)
        if 'f0' in feats_i and 'f0' in feats_j:
            f0_i = feats_i['f0'][min(t, len(feats_i['f0']) - 1)]
            f0_j = feats_j['f0'][min(t, len(feats_j['f0']) - 1)]
            if f0_i > 0 and f0_j > 0:
                # Cents difference
                cents_diff = 1200 * np.log2(f0_j / f0_i)
                pitch_cost = abs(cents_diff) / 100.0  # Normalize
                cost += self.w_pitch * pitch_cost
        
        return float(cost)
    
    def _viterbi_with_transitions(
        self,
        scores: np.ndarray,
        transition_costs: np.ndarray,
    ) -> np.ndarray:
        """Viterbi algorithm with transition costs"""
        T, N = scores.shape
        
        # DP table
        dp = np.full((T, N), -np.inf, dtype=np.float64)
        backtrace = np.zeros((T, N), dtype=np.int32)
        
        # Initial state
        dp[0] = scores[0]
        
        # Forward pass
        for t in range(1, T):
            for n in range(N):
                # Consider all previous states
                prev_scores = dp[t - 1] - transition_costs[t - 1, :, n]
                best_prev = np.argmax(prev_scores)
                dp[t, n] = scores[t, n] + prev_scores[best_prev]
                backtrace[t, n] = best_prev
        
        # Backward pass
        path = np.zeros(T, dtype=np.int32)
        path[-1] = np.argmax(dp[-1])
        
        for t in range(T - 2, -1, -1):
            path[t] = backtrace[t + 1, path[t + 1]]
        
        return path







