"""
Module 1.13: Micro-Timing Alignment
Sample-accurate timing correction
"""

import numpy as np
from typing import Tuple


class MicroTimingAligner:
    """Sample-accurate timing alignment"""
    
    def align(self, audio: np.ndarray, reference: np.ndarray, sr: int) -> np.ndarray:
        """Align audio to reference with sample accuracy"""
        # Cross-correlation for alignment
        correlation = np.correlate(audio, reference, mode='full')
        shift = np.argmax(correlation) - len(reference) + 1
        
        if shift > 0:
            return np.concatenate([np.zeros(shift, dtype=np.float32), audio])
        elif shift < 0:
            return audio[abs(shift):]
        return audio







