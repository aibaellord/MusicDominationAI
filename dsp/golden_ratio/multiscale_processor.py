"""
Multi-Scale Golden Ratio Processing
Applies Golden Ratio at all time/frequency scales simultaneously.
Creates coherent processing across all scales.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple, Callable
import numpy as np
from scipy import signal
import librosa

# Golden Ratio constant
PHI = 1.61803398875


class MultiScaleGoldenRatioProcessor:
    """
    Processes audio at multiple scales using Golden Ratio principles.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.phi = PHI
        
        # Define scales
        self.time_scales = {
            "sample": 1.0 / sr,  # Sample level
            "microsecond": 0.0001,  # 100 microseconds
            "millisecond": 0.001,  # 1 millisecond
            "short_term": 0.1,  # 100 milliseconds
            "phrase": 1.0,  # 1 second
            "section": 10.0,  # 10 seconds
            "song": 180.0,  # 3 minutes
        }
        
        # Frequency scales (Golden Ratio based)
        self.freq_scales = self._generate_phi_freq_scales()
    
    def _generate_phi_freq_scales(self) -> Dict[str, float]:
        """Generate Golden Ratio-based frequency scales."""
        base_freq = 20.0  # Start at 20 Hz
        
        scales = {}
        current = base_freq
        
        for i in range(10):
            scale_name = f"band_{i}"
            scales[scale_name] = current
            current = current * self.phi
        
        return scales
    
    def process_multi_scale(
        self,
        audio: np.ndarray,
        processing_func: Callable,
        scale_weights: Optional[Dict[str, float]] = None,
    ) -> np.ndarray:
        """
        Process audio at multiple scales with Golden Ratio relationships.
        
        Args:
            audio: Input audio
            processing_func: Function to apply at each scale (audio, scale_info) -> processed
            scale_weights: Optional weights for each scale
            
        Returns:
            Processed audio with multi-scale coherence
        """
        if scale_weights is None:
            # Default: Golden Ratio-based weights
            scale_weights = self._generate_phi_weights()
        
        # Process at each time scale
        processed_by_scale = {}
        
        for scale_name, scale_time in self.time_scales.items():
            # Calculate scale-specific parameters
            scale_samples = int(scale_time * self.sr)
            
            if scale_samples < len(audio):
                # Process at this scale
                scale_info = {
                    "name": scale_name,
                    "time": scale_time,
                    "samples": scale_samples,
                    "weight": scale_weights.get(scale_name, 1.0),
                }
                
                processed = processing_func(audio, scale_info)
                processed_by_scale[scale_name] = processed
            else:
                # Scale too large: use full audio
                scale_info = {
                    "name": scale_name,
                    "time": scale_time,
                    "samples": len(audio),
                    "weight": scale_weights.get(scale_name, 1.0),
                }
                processed = processing_func(audio, scale_info)
                processed_by_scale[scale_name] = processed
        
        # Combine processed scales with Golden Ratio weighting
        combined = self._combine_scales(processed_by_scale, scale_weights)
        
        return combined.astype(np.float32)
    
    def _generate_phi_weights(self) -> Dict[str, float]:
        """Generate Golden Ratio-based weights for scales."""
        weights = {}
        total = 0.0
        
        # Generate weights using Golden Ratio
        for i, scale_name in enumerate(self.time_scales.keys()):
            weight = 1.0 / (self.phi ** i)
            weights[scale_name] = weight
            total += weight
        
        # Normalize
        for scale_name in weights:
            weights[scale_name] /= total
        
        return weights
    
    def _combine_scales(
        self,
        processed_by_scale: Dict[str, np.ndarray],
        weights: Dict[str, float],
    ) -> np.ndarray:
        """Combine processed scales with Golden Ratio weighting."""
        # Get target length
        target_length = max(len(audio) for audio in processed_by_scale.values())
        
        # Initialize combined
        combined = np.zeros(target_length, dtype=np.float64)
        total_weight = 0.0
        
        for scale_name, processed in processed_by_scale.items():
            weight = weights.get(scale_name, 1.0)
            
            # Resample to target length if needed
            if len(processed) != target_length:
                processed_resampled = signal.resample(processed, target_length)
            else:
                processed_resampled = processed
            
            # Add with weight
            combined += processed_resampled * weight
            total_weight += weight
        
        # Normalize
        if total_weight > 0:
            combined /= total_weight
        
        return combined
    
    def apply_phi_at_scale(
        self,
        audio: np.ndarray,
        scale_name: str,
        parameter_name: str,
        base_value: float,
    ) -> float:
        """
        Calculate Golden Ratio-based parameter value for specific scale.
        
        Args:
            audio: Input audio (for context)
            scale_name: Name of scale
            parameter_name: Name of parameter
            base_value: Base parameter value
            
        Returns:
            Golden Ratio-adjusted parameter value
        """
        # Get scale index
        scale_index = list(self.time_scales.keys()).index(scale_name)
        
        # Apply Golden Ratio
        phi_adjusted = base_value * (self.phi ** scale_index)
        
        return phi_adjusted
    
    def create_fractal_phi_pattern(
        self,
        duration: float,
        base_pattern: List[float],
        num_iterations: int = 3,
    ) -> np.ndarray:
        """
        Create fractal pattern using Golden Ratio and base pattern.
        
        Args:
            duration: Duration in seconds
            base_pattern: Base pattern to fractalize
            num_iterations: Number of fractal iterations
            
        Returns:
            Fractal pattern
        """
        n_samples = int(duration * self.sr)
        pattern = np.zeros(n_samples)
        
        # Start with base pattern
        current_pattern = np.array(base_pattern)
        
        for iteration in range(num_iterations):
            # Scale pattern by Golden Ratio
            scale_factor = self.phi ** iteration
            scaled_pattern = current_pattern * scale_factor
            
            # Tile pattern
            pattern_length = len(scaled_pattern)
            num_tiles = n_samples // pattern_length
            
            for i in range(num_tiles):
                start_idx = i * pattern_length
                end_idx = start_idx + pattern_length
                if end_idx <= n_samples:
                    pattern[start_idx:end_idx] = scaled_pattern
            
            # Update pattern for next iteration
            current_pattern = np.tile(scaled_pattern, 2)
        
        return pattern
    
    def analyze_multi_scale_coherence(
        self,
        audio: np.ndarray,
    ) -> Dict:
        """
        Analyze coherence across multiple scales.
        
        Args:
            audio: Input audio
            
        Returns:
            Multi-scale coherence analysis
        """
        coherence_by_scale = {}
        
        for scale_name, scale_time in self.time_scales.items():
            scale_samples = int(scale_time * self.sr)
            
            if scale_samples < len(audio):
                # Analyze at this scale
                # Divide into segments
                num_segments = len(audio) // scale_samples
                
                if num_segments > 1:
                    segments = [
                        audio[i * scale_samples:(i + 1) * scale_samples]
                        for i in range(num_segments)
                    ]
                    
                    # Calculate coherence between segments
                    if len(segments) > 1:
                        # Cross-correlation between adjacent segments
                        correlations = []
                        for i in range(len(segments) - 1):
                            corr = np.corrcoef(segments[i], segments[i + 1])[0, 1]
                            correlations.append(corr)
                        
                        coherence = np.mean(correlations) if correlations else 0.0
                    else:
                        coherence = 1.0
                else:
                    coherence = 1.0
                
                coherence_by_scale[scale_name] = {
                    "coherence": float(coherence),
                    "scale_time": scale_time,
                    "num_segments": num_segments,
                }
        
        # Overall coherence
        overall_coherence = np.mean([
            info["coherence"] for info in coherence_by_scale.values()
        ])
        
        return {
            "coherence_by_scale": coherence_by_scale,
            "overall_coherence": float(overall_coherence),
        }
    
    def process_with_scale_invariance(
        self,
        audio: np.ndarray,
        processing_func: Callable,
    ) -> np.ndarray:
        """
        Process audio with scale-invariant Golden Ratio application.
        
        Ensures processing is coherent regardless of audio length.
        
        Args:
            audio: Input audio
            processing_func: Processing function
            
        Returns:
            Processed audio
        """
        duration = len(audio) / self.sr
        
        # Calculate Golden Ratio points for this duration
        phi_points = self._calculate_phi_points(duration)
        
        # Process at each Golden Ratio point
        processed_segments = []
        prev_end = 0
        
        for phi_point in phi_points:
            if phi_point > prev_end:
                # Process segment
                start_sample = int(prev_end * self.sr)
                end_sample = int(phi_point * self.sr)
                
                if end_sample <= len(audio):
                    segment = audio[start_sample:end_sample]
                    
                    # Process segment
                    scale_info = {
                        "start_time": prev_end,
                        "end_time": phi_point,
                        "duration": phi_point - prev_end,
                    }
                    
                    processed_segment = processing_func(segment, scale_info)
                    processed_segments.append(processed_segment)
                    
                    prev_end = phi_point
        
        # Process remaining
        if prev_end < duration:
            start_sample = int(prev_end * self.sr)
            segment = audio[start_sample:]
            
            scale_info = {
                "start_time": prev_end,
                "end_time": duration,
                "duration": duration - prev_end,
            }
            
            processed_segment = processing_func(segment, scale_info)
            processed_segments.append(processed_segment)
        
        # Concatenate
        processed = np.concatenate(processed_segments)
        
        # Ensure correct length
        if len(processed) > len(audio):
            processed = processed[:len(audio)]
        elif len(processed) < len(audio):
            processed = np.pad(
                processed,
                (0, len(audio) - len(processed)),
                mode='constant'
            )
        
        return processed.astype(np.float32)
    
    def _calculate_phi_points(
        self,
        duration: float,
    ) -> List[float]:
        """Calculate Golden Ratio time points for duration."""
        points = []
        current = 0.0
        
        while current < duration:
            points.append(current)
            # Next point at Golden Ratio fraction
            segment = duration / (self.phi ** len(points))
            current += segment
        
        return points








