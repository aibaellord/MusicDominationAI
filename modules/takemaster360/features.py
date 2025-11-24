"""
Modules 1.5-1.7: Feature Extraction
Transient mapping, YIN pitch extraction, Viterbi pitch smoothing
"""

from __future__ import annotations

from typing import Optional, Tuple
import numpy as np
import librosa
import logging

logger = logging.getLogger(__name__)


class TransientMapper:
    """
    Module 1.5: Neural transient detection and mapping
    Sample-accurate transient detection
    """
    
    def __init__(self, hop_length: int = 512):
        self.hop_length = hop_length
    
    def map_transients(
        self,
        audio: np.ndarray,
        sr: int,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Detect and map transients.
        
        Returns:
            (transient_times, transient_strengths)
        """
        if audio.ndim > 1:
            audio = np.mean(audio, axis=0)
        
        # Detect onsets (transients)
        onset_frames = librosa.onset.onset_detect(
            y=audio,
            sr=sr,
            hop_length=self.hop_length,
            units='time',
            backtrack=True,
        )
        
        # Compute onset strength
        onset_strength = librosa.onset.onset_strength(
            y=audio,
            sr=sr,
            hop_length=self.hop_length,
        )
        
        # Map to sample-accurate positions
        transient_times = onset_frames.astype(np.float32)
        transient_strengths = np.interp(
            onset_frames * sr,
            np.arange(len(onset_strength)) * self.hop_length,
            onset_strength,
        ).astype(np.float32)
        
        return transient_times, transient_strengths
    
    def get_transient_map(
        self,
        audio: np.ndarray,
        sr: int,
    ) -> np.ndarray:
        """
        Get transient map (binary mask).
        
        Returns:
            Binary array indicating transient positions
        """
        transient_times, _ = self.map_transients(audio, sr)
        
        # Create binary mask
        mask = np.zeros(len(audio), dtype=np.bool_)
        for t in transient_times:
            idx = int(t * sr)
            if 0 <= idx < len(mask):
                # Mark transient region (small window)
                window = 512  # ~11ms at 44.1kHz
                start = max(0, idx - window // 2)
                end = min(len(mask), idx + window // 2)
                mask[start:end] = True
        
        return mask


class YINPitchExtractor:
    """
    Module 1.6: YIN pitch extraction
    High-precision pitch tracking
    """
    
    def __init__(
        self,
        frame_length: int = 2048,
        hop_length: int = 256,
        fmin: float = 80.0,
        fmax: float = 1000.0,
    ):
        self.frame_length = frame_length
        self.hop_length = hop_length
        self.fmin = fmin
        self.fmax = fmax
    
    def extract_pitch(
        self,
        audio: np.ndarray,
        sr: int,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Extract pitch using YIN algorithm.
        
        Returns:
            (f0_times, f0_values)
        """
        if audio.ndim > 1:
            audio = np.mean(audio, axis=0)
        
        # Use librosa's YIN implementation
        f0, voiced_flag, _ = librosa.pyin(
            audio,
            fmin=self.fmin,
            fmax=self.fmax,
            frame_length=self.frame_length,
            hop_length=self.hop_length,
            sr=sr,
        )
        
        # Convert to times
        times = librosa.frames_to_time(
            np.arange(len(f0)),
            sr=sr,
            hop_length=self.hop_length,
        )
        
        return times.astype(np.float32), f0.astype(np.float32)
    
    def extract_pitch_continuous(
        self,
        audio: np.ndarray,
        sr: int,
    ) -> np.ndarray:
        """
        Extract continuous pitch curve (interpolated).
        
        Returns:
            Pitch values at each sample
        """
        times, f0 = self.extract_pitch(audio, sr)
        
        # Interpolate to sample rate
        sample_times = np.arange(len(audio)) / sr
        f0_continuous = np.interp(
            sample_times,
            times,
            f0,
            left=f0[0] if len(f0) > 0 else 0.0,
            right=f0[-1] if len(f0) > 0 else 0.0,
        )
        
        return f0_continuous.astype(np.float32)


class ViterbiPitchSmoother:
    """
    Module 1.7: Viterbi pitch smoothing
    Temporal pitch coherence using Viterbi algorithm
    """
    
    def __init__(self, lambda_smooth: float = 0.8):
        self.lambda_smooth = lambda_smooth
    
    def smooth_pitch(
        self,
        f0: np.ndarray,
        times: Optional[np.ndarray] = None,
    ) -> np.ndarray:
        """
        Smooth pitch using Viterbi algorithm.
        
        Args:
            f0: Raw pitch values
            times: Optional time array
            
        Returns:
            Smoothed pitch values
        """
        if len(f0) == 0:
            return f0
        
        # Remove unvoiced (NaN/0) for processing
        valid_mask = ~(np.isnan(f0) | (f0 <= 0))
        
        if not np.any(valid_mask):
            return f0
        
        # Convert to log scale for better smoothing
        f0_log = np.log(np.maximum(f0, 1.0))
        
        # Viterbi smoothing
        smoothed_log = self._viterbi_smooth(f0_log, valid_mask)
        
        # Convert back to linear
        smoothed = np.exp(smoothed_log)
        
        # Preserve unvoiced regions
        smoothed[~valid_mask] = f0[~valid_mask]
        
        return smoothed.astype(np.float32)
    
    def _viterbi_smooth(
        self,
        f0_log: np.ndarray,
        valid_mask: np.ndarray,
    ) -> np.ndarray:
        """Viterbi algorithm for pitch smoothing"""
        T = len(f0_log)
        
        # State space: quantized pitch values
        # Use median as center
        median_pitch = np.median(f0_log[valid_mask])
        std_pitch = np.std(f0_log[valid_mask])
        
        # Create state space around median
        n_states = 50
        states = np.linspace(
            median_pitch - 3 * std_pitch,
            median_pitch + 3 * std_pitch,
            n_states,
        )
        
        # Initialize DP table
        dp = np.full((T, n_states), -np.inf, dtype=np.float64)
        backtrace = np.zeros((T, n_states), dtype=np.int32)
        
        # Initial state probabilities
        if valid_mask[0]:
            obs_cost = (f0_log[0] - states) ** 2
            dp[0] = -obs_cost
        else:
            dp[0] = 0.0
        
        # Forward pass
        for t in range(1, T):
            for s in range(n_states):
                # Observation cost
                if valid_mask[t]:
                    obs_cost = (f0_log[t] - states[s]) ** 2
                else:
                    obs_cost = 0.0
                
                # Transition cost (smoothness)
                prev_costs = dp[t - 1] + self.lambda_smooth * (states - states[s]) ** 2
                
                # Best previous state
                best_prev = np.argmin(prev_costs)
                dp[t, s] = -obs_cost + prev_costs[best_prev]
                backtrace[t, s] = best_prev
        
        # Backward pass
        path = np.zeros(T, dtype=np.int32)
        path[-1] = np.argmax(dp[-1])
        
        for t in range(T - 2, -1, -1):
            path[t] = backtrace[t + 1, path[t + 1]]
        
        # Convert path to smoothed pitch
        smoothed = states[path]
        
        return smoothed.astype(np.float32)







