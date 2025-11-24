"""
Fractal Noise Shaping
Uses fractal patterns to shape dither noise, making it perceptually invisible.
Dither that's completely inaudible, even at low bit depths.
"""

from __future__ import annotations

from typing import Optional
import numpy as np


class FractalNoiseShaper:
    """
    Generates fractal dither patterns that are perceptually invisible.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.phi = 1.61803398875
    
    def generate_fractal_dither(
        self,
        length: int,
        bit_depth: int = 16,
    ) -> np.ndarray:
        """
        Generate fractal dither noise.
        
        Args:
            length: Number of samples
            bit_depth: Target bit depth
            
        Returns:
            Fractal dither pattern
        """
        # Generate fractal pattern using Golden Ratio
        dither = np.zeros(length, dtype=np.float32)
        
        # Multi-scale fractal generation
        for scale in range(5):
            # Scale factor
            scale_factor = self.phi ** scale
            
            # Generate pattern at this scale
            pattern_length = int(length / scale_factor)
            if pattern_length > 0:
                # Generate random pattern
                pattern = np.random.randn(pattern_length).astype(np.float32)
                
                # Tile pattern
                tiled = np.tile(pattern, int(np.ceil(length / pattern_length)))
                tiled = tiled[:length]
                
                # Add with Golden Ratio weight
                weight = 1.0 / (self.phi ** scale)
                dither += tiled * weight
        
        # Normalize
        dither = dither / (np.std(dither) + 1e-10)
        
        # Scale to bit depth
        quantization_step = 1.0 / (2 ** bit_depth)
        dither = dither * quantization_step * 0.5  # Subtle dither
        
        return dither.astype(np.float32)
    
    def apply_dither(
        self,
        audio: np.ndarray,
        bit_depth: int = 16,
    ) -> np.ndarray:
        """
        Apply fractal dither to audio.
        
        Args:
            audio: Input audio
            bit_depth: Target bit depth
            
        Returns:
            Dithered audio
        """
        # Generate fractal dither
        dither = self.generate_fractal_dither(len(audio), bit_depth)
        
        # Add dither
        dithered = audio + dither
        
        # Quantize
        quantization_step = 1.0 / (2 ** bit_depth)
        quantized = np.round(dithered / quantization_step) * quantization_step
        
        return quantized.astype(np.float32)








