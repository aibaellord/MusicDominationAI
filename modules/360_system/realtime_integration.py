"""
Real-Time 360-Module System Integration
VST plugin integration for real-time processing
"""

from __future__ import annotations

from typing import Dict, Optional, Tuple
import numpy as np
import logging

from modules.360_system.orchestrator import System360Orchestrator
from dsp.realtime.maximum_realtime_engine import RealTimeMaximumQualityEngine

logger = logging.getLogger(__name__)


class Realtime360Integration:
    """
    Real-time integration of 360-module system for VST plugin.
    """
    
    def __init__(self, sr: int = 44100, buffer_size: int = 256):
        self.sr = sr
        self.buffer_size = buffer_size
        
        # Initialize real-time engine
        self.realtime_engine = RealTimeMaximumQualityEngine(
            sr=sr,
            buffer_size=buffer_size,
            lookahead_samples=512,
        )
        
        # Initialize 360 orchestrator (for offline processing)
        self.orchestrator = System360Orchestrator(sr=sr)
        
        # Real-time state
        self.current_emotion = np.array([0.5, 0.5, 0.5, 0.5], dtype=np.float32)
        self.processing_mode = "realtime"
        
        logger.info("Realtime360Integration initialized")
    
    def process_realtime(
        self,
        audio: np.ndarray,
        emotion: Optional[np.ndarray] = None,
    ) -> np.ndarray:
        """
        Process audio in real-time.
        
        Args:
            audio: Input audio buffer
            emotion: Optional emotion vector
            
        Returns:
            Processed audio
        """
        if emotion is not None:
            self.current_emotion = emotion
        
        # Process with real-time engine
        processed = self.realtime_engine.process_realtime(audio)
        
        return processed.astype(np.float32)
    
    def set_emotion(self, emotion: np.ndarray):
        """Set target emotion for real-time processing"""
        self.current_emotion = emotion
    
    def get_processing_stats(self) -> Dict:
        """Get real-time processing statistics"""
        return self.realtime_engine.processing_stats






