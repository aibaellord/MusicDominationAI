"""
Sacred Geometry Spatial Audio Engine
3D spatialization using Golden Ratio and fractal patterns.
Natural spatial movement based on sacred geometry.
"""

from __future__ import annotations

from typing import Dict, Optional, Tuple
import numpy as np

PHI = 1.61803398875


class SacredGeometrySpatializer:
    """
    Creates natural spatial movement using Golden Ratio and fractals.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.phi = PHI
    
    def spatialize(
        self,
        audio: np.ndarray,
        duration: float,
        trajectory_type: str = "golden_spiral",
    ) -> np.ndarray:
        """
        Spatialize audio using sacred geometry.
        
        Args:
            audio: Input audio (mono)
            duration: Duration in seconds
            trajectory_type: "golden_spiral", "fractal", "phi_pan"
            
        Returns:
            Stereo spatialized audio
        """
        n_samples = len(audio)
        
        if trajectory_type == "golden_spiral":
            pan_positions = self._generate_golden_spiral(n_samples, duration)
        elif trajectory_type == "fractal":
            pan_positions = self._generate_fractal_trajectory(n_samples, duration)
        else:
            pan_positions = self._generate_phi_pan(n_samples, duration)
        
        # Apply panning
        stereo = self._apply_panning(audio, pan_positions)
        
        return stereo.astype(np.float32)
    
    def _generate_golden_spiral(
        self,
        n_samples: int,
        duration: float,
    ) -> np.ndarray:
        """Generate Golden Ratio-based spatial trajectory."""
        t = np.linspace(0, duration, n_samples)
        
        # Golden spiral in 2D (pan space)
        angle = 2 * np.pi * t * self.phi
        radius = t / duration
        
        # Map to pan position (-1 to 1)
        pan = np.sin(angle) * radius
        
        return pan.astype(np.float32)
    
    def _generate_fractal_trajectory(
        self,
        n_samples: int,
        duration: float,
    ) -> np.ndarray:
        """Generate fractal spatial trajectory."""
        # Multi-scale fractal pattern
        pan = np.zeros(n_samples, dtype=np.float32)
        
        for scale in range(5):
            scale_factor = self.phi ** scale
            pattern_length = int(n_samples / scale_factor)
            
            if pattern_length > 0:
                pattern = np.sin(2 * np.pi * np.linspace(0, 1, pattern_length))
                tiled = np.tile(pattern, int(np.ceil(n_samples / pattern_length)))
                tiled = tiled[:n_samples]
                
                weight = 1.0 / (self.phi ** scale)
                pan += tiled * weight
        
        # Normalize to [-1, 1]
        pan = pan / (np.max(np.abs(pan)) + 1e-10)
        
        return pan.astype(np.float32)
    
    def _generate_phi_pan(
        self,
        n_samples: int,
        duration: float,
    ) -> np.ndarray:
        """Generate Golden Ratio-based panning."""
        # Pan positions at Golden Ratio intervals
        pan = np.zeros(n_samples, dtype=np.float32)
        
        current = 0
        pan_value = -1.0
        direction = 1
        
        while current < n_samples:
            # Golden Ratio interval
            interval = int(n_samples / (self.phi ** len(pan[pan != 0])))
            interval = max(1, interval)
            
            end = min(current + interval, n_samples)
            pan[current:end] = pan_value
            
            # Update for next interval
            current = end
            pan_value += direction * (2.0 / self.phi)
            
            if pan_value > 1.0:
                pan_value = 1.0
                direction = -1
            elif pan_value < -1.0:
                pan_value = -1.0
                direction = 1
        
        return pan.astype(np.float32)
    
    def _apply_panning(
        self,
        audio: np.ndarray,
        pan_positions: np.ndarray,
    ) -> np.ndarray:
        """Apply panning using Golden Ratio-based pan law."""
        stereo = np.zeros((len(audio), 2), dtype=np.float32)
        
        for i in range(len(audio)):
            pan = pan_positions[i]
            
            # Golden Ratio-based pan law
            # Left: cos(pan * π/2 * φ)
            # Right: sin(pan * π/2 * φ)
            left_gain = np.cos((pan + 1) * np.pi / 4 * self.phi)
            right_gain = np.sin((pan + 1) * np.pi / 4 * self.phi)
            
            # Normalize
            total = left_gain + right_gain
            if total > 0:
                left_gain /= total
                right_gain /= total
            
            stereo[i, 0] = audio[i] * left_gain
            stereo[i, 1] = audio[i] * right_gain
        
        return stereo








