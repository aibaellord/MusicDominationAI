"""
Module 1.25: Preview Renderer
Low-res + high-res preview generation
"""

import numpy as np
import librosa


class PreviewRenderer:
    """Generate preview renders"""
    
    def render_preview(
        self,
        audio: np.ndarray,
        sr: int,
        quality: str = "low",
    ) -> np.ndarray:
        """Render preview"""
        if quality == "low":
            # Downsample for fast preview
            preview_sr = 16000
            preview = librosa.resample(audio, orig_sr=sr, target_sr=preview_sr)
        else:
            preview = audio
        
        return preview.astype(np.float32)







