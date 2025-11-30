"""
Neural Feedback Optimizer
Real-time neural feedback optimization.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

from .eeg_interface import EEGInterface

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class NeuralFeedbackResult:
    """Result of neural feedback optimization."""
    audio: np.ndarray
    improvement: float
    iterations: int
    final_alignment: float


class NeuralFeedbackOptimizer:
    """
    Neural Feedback Optimizer.
    
    - Play audio, measure brain response
    - Optimize audio to trigger desired brain state
    - Iterate until optimal response
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Neural Feedback Optimizer."""
        self.sr = sr
        self.eeg = EEGInterface(sr=sr)
        
        logger.info("NeuralFeedbackOptimizer initialized")
    
    def optimize(
        self,
        audio: np.ndarray,
        target_state: str = 'relaxed_focus',
        iterations: int = 10,
    ) -> NeuralFeedbackResult:
        """
        Optimize through neural feedback.
        
        Args:
            audio: Input audio
            target_state: Target brain state
            iterations: Number of feedback iterations
            
        Returns:
            NeuralFeedbackResult
        """
        # Initial measurement
        initial_alignment = self._measure_alignment(audio, target_state)
        
        current = audio.copy()
        best = audio.copy()
        best_alignment = initial_alignment
        
        for i in range(iterations):
            # Measure current state
            alignment = self._measure_alignment(current, target_state)
            
            if alignment > best_alignment:
                best = current.copy()
                best_alignment = alignment
            
            # Apply optimization based on feedback
            current = self._apply_feedback(current, target_state, alignment)
        
        improvement = best_alignment - initial_alignment
        
        logger.info(f"Neural feedback: improvement={improvement:.3f}, alignment={best_alignment:.3f}")
        
        return NeuralFeedbackResult(
            audio=best.astype(np.float32),
            improvement=improvement,
            iterations=iterations,
            final_alignment=best_alignment,
        )
    
    def _measure_alignment(
        self,
        audio: np.ndarray,
        target_state: str,
    ) -> float:
        """Measure alignment with target state."""
        eeg_result = self.eeg.optimize(audio, target_state)
        
        # Target profiles for each state
        targets = {
            'relaxed_focus': {'alpha': 0.8, 'theta': 0.4, 'beta': 0.3},
            'creative': {'theta': 0.7, 'alpha': 0.5, 'gamma': 0.4},
            'energized': {'beta': 0.7, 'gamma': 0.5},
            'calm': {'alpha': 0.8, 'delta': 0.3},
        }
        
        target = targets.get(target_state, targets['relaxed_focus'])
        
        # Calculate alignment score
        alignment = 0
        count = 0
        
        if 'alpha' in target:
            alignment += 1 - abs(eeg_result.alpha_alignment - target['alpha'])
            count += 1
        if 'theta' in target:
            alignment += 1 - abs(eeg_result.theta_alignment - target['theta'])
            count += 1
        if 'beta' in target:
            alignment += 1 - abs(eeg_result.beta_alignment - target['beta'])
            count += 1
        if 'gamma' in target:
            alignment += 1 - abs(eeg_result.gamma_alignment - target.get('gamma', 0.3))
            count += 1
        
        return alignment / count if count > 0 else 0.5
    
    def _apply_feedback(
        self,
        audio: np.ndarray,
        target_state: str,
        current_alignment: float,
    ) -> np.ndarray:
        """Apply optimization based on feedback."""
        # Use EEG interface to optimize
        result = self.eeg.optimize(audio, target_state)
        
        # Blend with original based on alignment
        # Higher alignment = less change needed
        blend = 1 - current_alignment
        
        return ((1 - blend * 0.5) * audio + blend * 0.5 * result.audio).astype(np.float32)
