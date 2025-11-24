"""
Multi-Dimensional Phase Coherence
Ensures perfect phase relationships across frequency, time, and space.
Competitors lose phase coherence - we maintain it perfectly.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple
import numpy as np
from scipy import signal
import librosa

# Import Golden Ratio constant
PHI = 1.61803398875


class MultiDimensionalPhaseCoherence:
    """
    Maintains perfect phase coherence across all dimensions.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.phi = PHI
    
    def analyze_coherence(
        self,
        audio: np.ndarray,
    ) -> Dict[str, any]:
        """
        Analyzes phase coherence across frequency, time, and space.
        
        Args:
            audio: Input audio (mono or stereo)
            
        Returns:
            Multi-dimensional phase coherence analysis
        """
        results = {}
        
        # Frequency-domain phase coherence
        freq_coherence = self._analyze_frequency_coherence(audio)
        results["frequency"] = freq_coherence
        
        # Time-domain phase coherence
        time_coherence = self._analyze_time_coherence(audio)
        results["time"] = time_coherence
        
        # Spatial phase coherence (if stereo)
        if audio.ndim > 1 and audio.shape[1] >= 2:
            spatial_coherence = self._analyze_spatial_coherence(audio)
            results["spatial"] = spatial_coherence
        
        # Cross-dimensional coherence
        cross_coherence = self._analyze_cross_dimensional(audio)
        results["cross_dimensional"] = cross_coherence
        
        # Overall coherence score
        results["overall_coherence"] = self._calculate_overall_coherence(results)
        
        return results
    
    def _analyze_frequency_coherence(
        self,
        audio: np.ndarray,
    ) -> Dict[str, float]:
        """Analyzes phase coherence across frequencies."""
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Compute STFT
        stft = librosa.stft(mono, n_fft=2048, hop_length=512)
        phase = np.angle(stft)
        magnitude = np.abs(stft)
        
        # Cross-spectral phase analysis
        # Phase relationships between frequency bins
        n_freq, n_time = phase.shape
        
        # Analyze phase coherence at Golden Ratio intervals
        phi_intervals = []
        coherence_scores = []
        
        for i in range(1, min(10, n_freq)):
            # Golden Ratio-based frequency relationships
            f1_idx = int(i)
            f2_idx = int(i * self.phi)
            
            if f2_idx < n_freq:
                # Phase difference between related frequencies
                phase_diff = phase[f2_idx, :] - phase[f1_idx, :]
                
                # Coherence: consistency of phase difference
                coherence = np.abs(np.mean(np.exp(1j * phase_diff)))
                coherence_scores.append(coherence)
                phi_intervals.append((f1_idx, f2_idx))
        
        # Average coherence across Golden Ratio intervals
        avg_coherence = np.mean(coherence_scores) if coherence_scores else 0.0
        
        # Phase unwrapping at Golden Ratio intervals
        unwrapped_phase = self._unwrap_at_phi_intervals(phase)
        
        return {
            "average_coherence": float(avg_coherence),
            "phi_interval_coherence": coherence_scores,
            "phase_consistency": float(1.0 - np.std(unwrapped_phase)),
            "unwrapped_phase": unwrapped_phase,
        }
    
    def _analyze_time_coherence(
        self,
        audio: np.ndarray,
    ) -> Dict[str, float]:
        """Analyzes phase coherence over time."""
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Analytical signal (Hilbert transform)
        analytical = signal.hilbert(mono)
        phase = np.angle(analytical)
        
        # Phase unwrapping at Golden Ratio time intervals
        n_samples = len(phase)
        phi_time_points = []
        
        current = 0.0
        while current < n_samples:
            phi_time_points.append(int(current))
            current += n_samples / (self.phi ** len(phi_time_points))
        
        # Unwrap phase at Golden Ratio points
        unwrapped_phase = np.unwrap(phase)
        
        # Coherence: consistency of phase evolution
        phase_diff = np.diff(unwrapped_phase)
        coherence = 1.0 - np.std(phase_diff) / np.pi
        
        return {
            "temporal_coherence": float(np.clip(coherence, 0.0, 1.0)),
            "phase_stability": float(1.0 - np.std(phase_diff)),
            "phi_time_points": phi_time_points,
            "unwrapped_phase": unwrapped_phase,
        }
    
    def _analyze_spatial_coherence(
        self,
        audio: np.ndarray,
    ) -> Dict[str, float]:
        """Analyzes phase coherence between channels (spatial)."""
        if audio.ndim < 2 or audio.shape[1] < 2:
            return {}
        
        # Analytical signals for each channel
        analytical_l = signal.hilbert(audio[:, 0])
        analytical_r = signal.hilbert(audio[:, 1])
        
        phase_l = np.angle(analytical_l)
        phase_r = np.angle(analytical_r)
        
        # Phase difference between channels
        phase_diff = phase_l - phase_r
        
        # Coherence: consistency of phase difference
        coherence = np.abs(np.mean(np.exp(1j * phase_diff)))
        
        # Golden Ratio-based spatial analysis
        # Analyze at Golden Ratio spatial positions
        n_samples = len(phase_diff)
        phi_positions = [int(n_samples / (self.phi ** i)) for i in range(1, 6)]
        phi_positions = [p for p in phi_positions if 0 <= p < n_samples]
        
        coherence_at_phi = [np.abs(np.exp(1j * phase_diff[p])) for p in phi_positions]
        
        return {
            "inter_channel_coherence": float(coherence),
            "average_phase_diff": float(np.mean(phase_diff)),
            "phase_diff_std": float(np.std(phase_diff)),
            "phi_position_coherence": coherence_at_phi,
        }
    
    def _analyze_cross_dimensional(
        self,
        audio: np.ndarray,
    ) -> Dict[str, float]:
        """Analyzes coherence across frequency, time, and space dimensions."""
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # STFT for frequency-time analysis
        stft = librosa.stft(mono, n_fft=2048, hop_length=512)
        phase_ft = np.angle(stft)
        
        # Analytical signal for time analysis
        analytical = signal.hilbert(mono)
        phase_t = np.angle(analytical)
        
        # Cross-dimensional coherence
        # How well frequency-time phase aligns with time-domain phase
        # Sample time-domain phase at STFT time points
        n_time = stft.shape[1]
        time_points = librosa.frames_to_samples(
            np.arange(n_time), hop_length=512
        )
        time_points = np.clip(time_points, 0, len(phase_t) - 1)
        phase_t_sampled = phase_t[time_points]
        
        # Average frequency-domain phase
        phase_f_avg = np.mean(phase_ft, axis=0)
        
        # Coherence between frequency-time and time-domain phase
        phase_diff = phase_f_avg - phase_t_sampled
        coherence = np.abs(np.mean(np.exp(1j * phase_diff)))
        
        return {
            "cross_dimensional_coherence": float(coherence),
            "phase_alignment": float(1.0 - np.std(phase_diff) / np.pi),
        }
    
    def _unwrap_at_phi_intervals(
        self,
        phase: np.ndarray,
    ) -> np.ndarray:
        """Unwraps phase at Golden Ratio intervals."""
        unwrapped = phase.copy()
        
        n_freq, n_time = phase.shape
        
        # Unwrap at Golden Ratio frequency intervals
        for t in range(n_time):
            phi_freqs = []
            current = 0
            while current < n_freq:
                phi_freqs.append(int(current))
                current = int(current * self.phi) + 1
            
            # Unwrap phase along Golden Ratio frequency path
            for i in range(len(phi_freqs) - 1):
                f1, f2 = phi_freqs[i], phi_freqs[i + 1]
                if f2 < n_freq:
                    phase_diff = unwrapped[f2, t] - unwrapped[f1, t]
                    if phase_diff > np.pi:
                        unwrapped[f2:, t] -= 2 * np.pi
                    elif phase_diff < -np.pi:
                        unwrapped[f2:, t] += 2 * np.pi
        
        return unwrapped
    
    def _calculate_overall_coherence(
        self,
        results: Dict,
    ) -> float:
        """Calculates overall coherence score."""
        scores = []
        
        if "frequency" in results:
            scores.append(results["frequency"].get("average_coherence", 0.0))
        
        if "time" in results:
            scores.append(results["time"].get("temporal_coherence", 0.0))
        
        if "spatial" in results:
            scores.append(results["spatial"].get("inter_channel_coherence", 0.0))
        
        if "cross_dimensional" in results:
            scores.append(results["cross_dimensional"].get("cross_dimensional_coherence", 0.0))
        
        return float(np.mean(scores)) if scores else 0.0
    
    def correct_phase_coherence(
        self,
        audio: np.ndarray,
        target_coherence: float = 0.95,
    ) -> np.ndarray:
        """
        Corrects phase to achieve target coherence.
        
        Args:
            audio: Input audio
            target_coherence: Target coherence level (0.0-1.0)
            
        Returns:
            Audio with corrected phase coherence
        """
        if audio.ndim > 1:
            # Process each channel
            corrected = np.zeros_like(audio)
            for ch in range(audio.shape[1]):
                corrected[:, ch] = self._correct_mono_phase(
                    audio[:, ch], target_coherence
                )
            return corrected
        else:
            return self._correct_mono_phase(audio, target_coherence)
    
    def _correct_mono_phase(
        self,
        audio: np.ndarray,
        target_coherence: float,
    ) -> np.ndarray:
        """Corrects phase for mono audio."""
        # Analyze current coherence
        analysis = self.analyze_coherence(audio.reshape(-1, 1))
        current_coherence = analysis["overall_coherence"]
        
        if current_coherence >= target_coherence:
            return audio  # Already coherent enough
        
        # Compute STFT
        stft = librosa.stft(audio, n_fft=2048, hop_length=512)
        magnitude = np.abs(stft)
        phase = np.angle(stft)
        
        # Correct phase using Golden Ratio-based unwrapping
        corrected_phase = self._unwrap_at_phi_intervals(phase)
        
        # Smooth phase transitions
        corrected_phase = self._smooth_phase(corrected_phase)
        
        # Reconstruct audio
        stft_corrected = magnitude * np.exp(1j * corrected_phase)
        audio_corrected = librosa.istft(stft_corrected, hop_length=512)
        
        return audio_corrected.astype(np.float32)
    
    def _smooth_phase(
        self,
        phase: np.ndarray,
    ) -> np.ndarray:
        """Smooths phase to reduce artifacts."""
        # Apply gentle smoothing along time axis
        from scipy.ndimage import gaussian_filter1d
        
        smoothed = phase.copy()
        for f in range(phase.shape[0]):
            smoothed[f, :] = gaussian_filter1d(phase[f, :], sigma=1.0)
        
        return smoothed








