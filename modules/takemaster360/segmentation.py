"""
Module 1.8: Phrase Segmentation
Musical phrase detection with golden ratio alignment
"""

from __future__ import annotations

from typing import List, Tuple
import numpy as np
import librosa
import logging

logger = logging.getLogger(__name__)


class PhraseSegmenter:
    """
    Musical phrase detection with golden ratio alignment.
    """
    
    GOLDEN_RATIO = 1.618033988749895
    
    def __init__(self, hop_length: int = 512):
        self.hop_length = hop_length
    
    def detect_phrases(
        self,
        audio: np.ndarray,
        sr: int,
        use_golden_ratio: bool = True,
    ) -> List[Tuple[float, float]]:
        """
        Detect musical phrases.
        
        Returns:
            List of (start_time, end_time) tuples
        """
        if audio.ndim > 1:
            audio = np.mean(audio, axis=0)
        
        # Detect onsets as phrase boundaries
        onset_times = librosa.onset.onset_detect(
            y=audio,
            sr=sr,
            hop_length=self.hop_length,
            units='time',
        )
        
        # Group onsets into phrases
        phrases = self._group_onsets_into_phrases(onset_times, len(audio) / sr)
        
        # Apply golden ratio alignment if requested
        if use_golden_ratio:
            phrases = self._align_to_golden_ratio(phrases, len(audio) / sr)
        
        return phrases
    
    def _group_onsets_into_phrases(
        self,
        onset_times: np.ndarray,
        duration: float,
    ) -> List[Tuple[float, float]]:
        """Group onsets into phrases based on timing"""
        if len(onset_times) == 0:
            return [(0.0, duration)]
        
        phrases = []
        start = 0.0
        
        for i, onset in enumerate(onset_times):
            if i == len(onset_times) - 1:
                # Last phrase
                phrases.append((start, duration))
            else:
                # Phrase ends at next onset
                phrases.append((start, float(onset)))
                start = float(onset)
        
        return phrases
    
    def _align_to_golden_ratio(
        self,
        phrases: List[Tuple[float, float]],
        duration: float,
    ) -> List[Tuple[float, float]]:
        """Align phrase boundaries to golden ratio positions"""
        if len(phrases) == 0:
            return phrases
        
        # Calculate golden ratio positions
        phi = self.GOLDEN_RATIO
        golden_positions = []
        
        # Major golden ratio divisions
        for i in range(1, 10):
            pos = duration / (phi ** i)
            if pos > 0.1:  # Minimum phrase length
                golden_positions.append(pos)
        
        golden_positions = sorted(golden_positions)
        
        # Align phrase boundaries to nearest golden ratio position
        aligned_phrases = []
        for start, end in phrases:
            # Find nearest golden ratio position
            if golden_positions:
                nearest_start = min(golden_positions, key=lambda x: abs(x - start))
                nearest_end = min(golden_positions, key=lambda x: abs(x - end))
                
                # Use if close enough (within 10% of phrase length)
                phrase_len = end - start
                if abs(nearest_start - start) < phrase_len * 0.1:
                    start = nearest_start
                if abs(nearest_end - end) < phrase_len * 0.1:
                    end = nearest_end
            
            aligned_phrases.append((start, end))
        
        return aligned_phrases







