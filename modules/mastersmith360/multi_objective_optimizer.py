"""
Module 4.1: Multi-Objective Optimizer
Pareto optimization for mastering
"""

from __future__ import annotations

from typing import Dict, Optional, Tuple
import numpy as np
import logging

from ai.optimization.pareto_multi_objective import ParetoMultiObjectiveOptimizer

logger = logging.getLogger(__name__)


class MultiObjectiveMasteringOptimizer:
    """
    Multi-objective optimization for mastering.
    """
    
    def __init__(self):
        self.optimizer = ParetoMultiObjectiveOptimizer()
    
    def optimize_mastering(
        self,
        audio: np.ndarray,
        sr: int,
        objectives: Optional[Dict[str, float]] = None,
    ) -> Tuple[np.ndarray, Dict]:
        """
        Optimize mastering parameters using multi-objective optimization.
        
        Args:
            audio: Input audio
            sr: Sample rate
            objectives: Objective weights
            
        Returns:
            (optimized_audio, metadata)
        """
        if objectives is None:
            objectives = {
                'loudness': 0.3,
                'clarity': 0.25,
                'dynamics': 0.25,
                'emotion': 0.2,
            }
        
        # Run optimization
        optimized_audio, opt_metadata = self.optimizer.optimize(
            audio,
            sr,
            objectives=objectives,
        )
        
        metadata = {
            'objectives': objectives,
            'optimization_metadata': opt_metadata,
        }
        
        return optimized_audio.astype(np.float32), metadata






