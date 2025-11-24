"""
Micro-Dynamic Golden Ratio Compression
Applies compression at Golden Ratio time constants for natural dynamics.
Natural-sounding compression that preserves micro-dynamics.
"""

from __future__ import annotations

from typing import Dict, Optional, Tuple
import numpy as np
from scipy import signal

# Golden Ratio constant
PHI = 1.61803398875


class GoldenRatioCompressor:
    """
    Compressor using Golden Ratio time constants for natural dynamics.
    """
    
    def __init__(
        self,
        sr: int = 44100,
        ratio: float = 4.0,
        threshold: float = -12.0,
        knee: float = 2.0,
    ):
        self.sr = sr
        self.ratio = ratio
        self.threshold = threshold  # dB
        self.knee = knee  # dB
        
        # Golden Ratio-based attack/release times
        self.attack_times = self._generate_phi_times()
        self.release_times = self._generate_phi_times(start_multiplier=2.0)
        
        # Multi-scale processing
        self.scales = {
            "micro": 0.001,  # 1ms
            "short": 0.01,   # 10ms
            "medium": 0.1,    # 100ms
            "long": 1.0,     # 1s
        }
    
    def _generate_phi_times(
        self,
        start_ms: float = 0.618,
        count: int = 8,
    ) -> np.ndarray:
        """
        Generate Golden Ratio-based time constants.
        
        Times: 0.618ms, 1.0ms, 1.618ms, 2.618ms, 4.236ms, etc.
        """
        times = []
        current = start_ms
        
        for i in range(count):
            times.append(current)
            current = current * PHI
        
        return np.array(times) / 1000.0  # Convert to seconds
    
    def process(
        self,
        audio: np.ndarray,
        mode: str = "multi_scale",
    ) -> np.ndarray:
        """
        Process audio with Golden Ratio compression.
        
        Args:
            audio: Input audio
            mode: "single_scale", "multi_scale", "fractal"
            
        Returns:
            Compressed audio
        """
        if mode == "multi_scale":
            return self._process_multi_scale(audio)
        elif mode == "fractal":
            return self._process_fractal(audio)
        else:
            return self._process_single_scale(audio)
    
    def _process_single_scale(
        self,
        audio: np.ndarray,
    ) -> np.ndarray:
        """Process with single Golden Ratio time constant."""
        # Use primary Golden Ratio attack/release
        attack_time = self.attack_times[2]  # 1.618ms
        release_time = self.release_times[2]  # ~2.618ms
        
        return self._apply_compression(
            audio,
            attack_time,
            release_time,
        )
    
    def _process_multi_scale(
        self,
        audio: np.ndarray,
    ) -> np.ndarray:
        """Process at multiple scales with Golden Ratio timing."""
        processed = audio.copy().astype(np.float64)
        
        # Process at each scale
        for scale_name, scale_time in self.scales.items():
            # Select appropriate Golden Ratio time constants
            attack_idx = min(2, len(self.attack_times) - 1)
            release_idx = min(3, len(self.release_times) - 1)
            
            attack_time = self.attack_times[attack_idx] * scale_time
            release_time = self.release_times[release_idx] * scale_time
            
            # Apply compression at this scale
            scale_processed = self._apply_compression(
                processed,
                attack_time,
                release_time,
            )
            
            # Blend with original (Golden Ratio weighting)
            blend_factor = 1.0 / PHI  # ~0.618
            processed = blend_factor * processed + (1 - blend_factor) * scale_processed
        
        return processed.astype(np.float32)
    
    def _process_fractal(
        self,
        audio: np.ndarray,
    ) -> np.ndarray:
        """Process with fractal compression curves."""
        # Generate fractal compression curve
        duration = len(audio) / self.sr
        compression_curve = self._generate_fractal_curve(duration)
        
        # Apply compression with fractal curve
        processed = audio.copy().astype(np.float64)
        
        # Use fractal curve to modulate compression amount
        for i, compression_amount in enumerate(compression_curve):
            sample_idx = int(i * len(audio) / len(compression_curve))
            if sample_idx < len(processed):
                # Apply compression proportional to fractal curve
                attack_time = self.attack_times[2] * (1.0 + compression_amount * 0.5)
                release_time = self.release_times[2] * (1.0 + compression_amount * 0.5)
                
                # Process small segment
                segment_start = max(0, sample_idx - 1024)
                segment_end = min(len(processed), sample_idx + 1024)
                segment = processed[segment_start:segment_end]
                
                segment_processed = self._apply_compression(
                    segment,
                    attack_time,
                    release_time,
                )
                
                processed[segment_start:segment_end] = segment_processed
        
        return processed.astype(np.float32)
    
    def _generate_fractal_curve(
        self,
        duration: float,
        num_points: int = 1000,
    ) -> np.ndarray:
        """Generate fractal compression curve using Golden Ratio."""
        times = np.linspace(0, duration, num_points)
        
        # Fractal pattern using Golden Ratio
        curve = np.zeros(num_points)
        base_freq = 1.0 / duration
        
        # Multiple Golden Ratio-based frequencies
        for i in range(5):
            freq = base_freq * (PHI ** i)
            amplitude = 1.0 / (PHI ** i)
            curve += amplitude * np.sin(2 * np.pi * freq * times)
        
        # Normalize to 0-1 range
        curve = (curve - curve.min()) / (curve.max() - curve.min() + 1e-10)
        
        return curve
    
    def _apply_compression(
        self,
        audio: np.ndarray,
        attack_time: float,
        release_time: float,
    ) -> np.ndarray:
        """
        Apply compression with specified attack/release times.
        
        Preserves micro-dynamics through careful envelope following.
        """
        # Convert threshold to linear
        threshold_linear = 10.0 ** (self.threshold / 20.0)
        
        # Calculate envelope
        envelope = np.abs(audio)
        
        # Smooth envelope with Golden Ratio time constants
        attack_coeff = np.exp(-1.0 / (attack_time * self.sr))
        release_coeff = np.exp(-1.0 / (release_time * self.sr))
        
        smoothed_envelope = np.zeros_like(envelope)
        smoothed_envelope[0] = envelope[0]
        
        for i in range(1, len(envelope)):
            if envelope[i] > smoothed_envelope[i - 1]:
                # Attack
                smoothed_envelope[i] = (
                    attack_coeff * smoothed_envelope[i - 1] +
                    (1 - attack_coeff) * envelope[i]
                )
            else:
                # Release
                smoothed_envelope[i] = (
                    release_coeff * smoothed_envelope[i - 1] +
                    (1 - release_coeff) * envelope[i]
                )
        
        # Calculate gain reduction
        gain_reduction = np.ones_like(smoothed_envelope)
        
        for i in range(len(smoothed_envelope)):
            if smoothed_envelope[i] > threshold_linear:
                # Above threshold: apply compression
                over_threshold = smoothed_envelope[i] - threshold_linear
                
                # Soft knee
                knee_factor = 1.0
                if self.knee > 0:
                    knee_start = threshold_linear * (1.0 - self.knee / 20.0)
                    if smoothed_envelope[i] < threshold_linear + self.knee / 20.0:
                        knee_factor = 0.5 + 0.5 * np.sin(
                            np.pi * (smoothed_envelope[i] - knee_start) / (self.knee / 10.0)
                        )
                
                # Compression ratio
                compressed_over = over_threshold / self.ratio
                target_level = threshold_linear + compressed_over
                
                # Gain reduction
                gain_reduction[i] = target_level / (smoothed_envelope[i] + 1e-10)
                gain_reduction[i] *= knee_factor
            else:
                # Below threshold: no compression
                gain_reduction[i] = 1.0
        
        # Apply gain reduction with micro-dynamic preservation
        # Use look-ahead for smoother compression
        lookahead_samples = int(0.005 * self.sr)  # 5ms lookahead
        gain_reduction_smooth = np.zeros_like(gain_reduction)
        
        for i in range(len(gain_reduction)):
            lookahead_end = min(i + lookahead_samples, len(gain_reduction))
            gain_reduction_smooth[i] = np.mean(gain_reduction[i:lookahead_end])
        
        # Apply compression
        compressed = audio * gain_reduction_smooth
        
        return compressed
    
    def get_processing_info(self) -> Dict:
        """Get information about Golden Ratio compression settings."""
        return {
            "attack_times_ms": (self.attack_times * 1000).tolist(),
            "release_times_ms": (self.release_times * 1000).tolist(),
            "phi": PHI,
            "scales": self.scales,
            "ratio": self.ratio,
            "threshold_db": self.threshold,
            "knee_db": self.knee,
        }








