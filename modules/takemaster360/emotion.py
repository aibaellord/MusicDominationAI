"""
Module 1.16: Emotional Contour Mapping
Emotion-aware take selection
"""

import numpy as np
from typing import Dict, Optional


class EmotionalContourMapper:
    """Map emotional contours for take selection"""
    
    def map_contour(
        self,
        take_emotions: Dict[str, np.ndarray],
        target_emotion: Optional[np.ndarray] = None,
    ) -> Dict[str, float]:
        """Map emotional similarity scores"""
        if target_emotion is None:
            return {tid: 0.5 for tid in take_emotions.keys()}
        
        scores = {}
        for tid, emotion in take_emotions.items():
            similarity = np.dot(emotion, target_emotion) / (
                np.linalg.norm(emotion) * np.linalg.norm(target_emotion) + 1e-8
            )
            scores[tid] = float(similarity)
        return scores







