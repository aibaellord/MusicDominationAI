"""
Golden Ratio Stem Arrangement
Arranges stems in space and time using Golden Ratio principles.
Natural, pleasing stem arrangement.
"""

from __future__ import annotations

from typing import Dict, List
import numpy as np

PHI = 1.61803398875


class GoldenRatioStemArranger:
    """
    Arranges stems using Golden Ratio principles.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.phi = PHI
    
    def arrange_stems(
        self,
        stems: Dict[str, np.ndarray],
    ) -> Dict[str, Dict]:
        """
        Arrange stems in space and time using Golden Ratio.
        
        Args:
            stems: Dictionary of stem_name -> audio
            
        Returns:
            Arrangement parameters for each stem
        """
        stem_names = list(stems.keys())
        max_length = max(len(audio) for audio in stems.values())
        duration = max_length / self.sr
        
        arrangements = {}
        
        for i, name in enumerate(stem_names):
            # Golden Ratio-based panning position
            pan_position = (i * self.phi) % 2.0 - 1.0  # Map to [-1, 1]
            
            # Golden Ratio timing for entrances/exits
            entrance_time = (i * duration) / (len(stem_names) * self.phi)
            exit_time = duration - (i * duration) / (len(stem_names) * self.phi)
            
            # Fractal volume automation
            volume_curve = self._generate_fractal_volume(duration)
            
            arrangements[name] = {
                "pan": float(pan_position),
                "entrance_time": float(entrance_time),
                "exit_time": float(exit_time),
                "volume_curve": volume_curve,
            }
        
        return arrangements
    
    def _generate_fractal_volume(
        self,
        duration: float,
    ) -> np.ndarray:
        """Generate fractal volume automation."""
        n_samples = int(duration * self.sr)
        volume = np.ones(n_samples, dtype=np.float32)
        
        # Add fractal variations
        for scale in range(3):
            scale_factor = self.phi ** scale
            pattern_length = int(n_samples / scale_factor)
            
            if pattern_length > 0:
                pattern = 1.0 + 0.1 * np.sin(2 * np.pi * np.linspace(0, 1, pattern_length))
                tiled = np.tile(pattern, int(np.ceil(n_samples / pattern_length)))
                tiled = tiled[:n_samples]
                
                weight = 1.0 / (self.phi ** scale)
                volume = volume * (1.0 - weight) + tiled * weight
        
        return volume








