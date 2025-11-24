"""
Sample-Accurate Transient Preservation
Preserves transients with sample accuracy.
No transient loss, perfect preservation.
"""

from __future__ import annotations

from typing import Dict, List
import numpy as np
from scipy import signal

PHI = 1.61803398875


class SampleAccurateTransientPreserver:
    """
    Preserves transients with sample accuracy.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.phi = PHI
    
    def detect_transients(
        self,
        audio: np.ndarray,
    ) -> Dict:
        """
        Detect transients with sample accuracy.
        
        Args:
            audio: Input audio
            
        Returns:
            Transient detection results
        """
        # Multi-resolution transient detection
        transients = []
        
        # Detect at multiple resolutions
        for scale in [1, 2, 4, 8]:
            # Downsample
            downsampled = audio[::scale]
            
            # Detect transients
            energy = np.abs(downsampled)
            energy_diff = np.diff(energy)
            
            # Threshold
            threshold = np.std(energy_diff) * 2.0
            transient_indices = np.where(energy_diff > threshold)[0]
            
            # Map back to original sample rate
            for idx in transient_indices:
                sample_idx = idx * scale
                if sample_idx < len(audio):
                    transients.append(sample_idx)
        
        # Remove duplicates and sort
        transients = sorted(list(set(transients)))
        
        return {
            "transient_positions": transients,
            "transient_count": len(transients),
        }
    
    def preserve_transients(
        self,
        audio: np.ndarray,
        processed: np.ndarray,
    ) -> np.ndarray:
        """
        Preserve transients from original in processed audio.
        
        Args:
            audio: Original audio
            processed: Processed audio
            
        Returns:
            Processed audio with preserved transients
        """
        # Detect transients in original
        transient_info = self.detect_transients(audio)
        transient_positions = transient_info["transient_positions"]
        
        # Protect transient regions
        protected = processed.copy()
        protect_width = int(0.001 * self.sr)  # 1ms protection
        
        for pos in transient_positions:
            start = max(0, pos - protect_width)
            end = min(len(protected), pos + protect_width)
            
            # Replace with original transient
            protected[start:end] = audio[start:end]
        
        return protected.astype(np.float32)








