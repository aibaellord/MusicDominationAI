"""
Buffer Management for Real-Time Processing
Efficient buffer management for low-latency processing.
"""

from __future__ import annotations

from typing import Optional
import numpy as np
from collections import deque
import threading


class RealTimeBufferManager:
    """
    Manages buffers for real-time processing.
    """
    
    def __init__(
        self,
        buffer_size: int = 256,
        num_buffers: int = 4,
    ):
        self.buffer_size = buffer_size
        self.num_buffers = num_buffers
        
        # Buffer pool
        self.input_buffers = deque(maxlen=num_buffers)
        self.output_buffers = deque(maxlen=num_buffers)
        
        # Thread safety
        self.lock = threading.Lock()
        
        # Initialize buffers
        for _ in range(num_buffers):
            self.input_buffers.append(np.zeros(buffer_size, dtype=np.float32))
            self.output_buffers.append(np.zeros(buffer_size, dtype=np.float32))
    
    def get_input_buffer(self) -> Optional[np.ndarray]:
        """Get available input buffer."""
        with self.lock:
            if self.input_buffers:
                return self.input_buffers.popleft()
        return None
    
    def return_input_buffer(self, buffer: np.ndarray):
        """Return input buffer to pool."""
        with self.lock:
            self.input_buffers.append(buffer)
    
    def get_output_buffer(self) -> Optional[np.ndarray]:
        """Get available output buffer."""
        with self.lock:
            if self.output_buffers:
                return self.output_buffers.popleft()
        return None
    
    def return_output_buffer(self, buffer: np.ndarray):
        """Return output buffer to pool."""
        with self.lock:
            self.output_buffers.append(buffer)
    
    def resize_buffers(self, new_size: int):
        """Resize all buffers."""
        with self.lock:
            self.buffer_size = new_size
            self.input_buffers.clear()
            self.output_buffers.clear()
            
            for _ in range(self.num_buffers):
                self.input_buffers.append(np.zeros(new_size, dtype=np.float32))
                self.output_buffers.append(np.zeros(new_size, dtype=np.float32))
