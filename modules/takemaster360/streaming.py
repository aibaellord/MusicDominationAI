"""
Module 1.28: Real-Time Streaming
Live preview during processing
"""

import numpy as np
from typing import Iterator


class RealTimeStreamer:
    """Stream audio in real-time"""
    
    def stream(
        self,
        audio: np.ndarray,
        chunk_size: int = 4096,
    ) -> Iterator[np.ndarray]:
        """Stream audio in chunks"""
        for i in range(0, len(audio), chunk_size):
            yield audio[i:i + chunk_size].astype(np.float32)







