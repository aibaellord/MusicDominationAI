"""
Collective Optimization
Optimize using collective intelligence.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Callable, Any
from dataclasses import dataclass
import logging

from .swarm_agent import SwarmAgent
from .swarm_consensus import SwarmConsensus

logger = logging.getLogger(__name__)


@dataclass
class CollectiveOptimizationResult:
    """Result of collective optimization."""
    audio: np.ndarray
    quality_score: float
    iterations: int
    consensus_score: float
    improvement: float


class CollectiveOptimization:
    """
    Optimize using collective intelligence.
    
    - Parallel exploration
    - Collective selection
    - Evolutionary improvement
    - Emergent optimization
    """
    
    def __init__(self, sr: int = 44100, num_agents: int = 100):
        """Initialize collective optimization."""
        self.sr = sr
        self.num_agents = num_agents
        
        # Create agents
        self.agents = [
            SwarmAgent(f"opt_agent_{i}", sr=sr)
            for i in range(num_agents)
        ]
        
        self.consensus = SwarmConsensus(sr=sr)
        
        logger.info(f"CollectiveOptimization initialized with {num_agents} agents")
    
    def optimize(
        self,
        audio: np.ndarray,
        quality_function: Optional[Callable] = None,
        max_iterations: int = 20,
        target_quality: float = 0.95,
    ) -> CollectiveOptimizationResult:
        """
        Optimize audio using collective.
        
        Args:
            audio: Input audio
            quality_function: Quality evaluation function
            max_iterations: Maximum iterations
            target_quality: Target quality score
            
        Returns:
            CollectiveOptimizationResult
        """
        logger.info("Starting collective optimization...")
        
        if quality_function is None:
            quality_function = self._default_quality
        
        initial_quality = quality_function(audio)
        current = audio.copy()
        
        for iteration in range(max_iterations):
            # Each agent processes
            results = []
            for agent in self.agents:
                processed = agent.process(current)
                quality = quality_function(processed)
                results.append({
                    'agent_id': agent.agent_id,
                    'audio': processed,
                    'quality': quality,
                })
            
            # Reach consensus
            consensus_result = self.consensus.reach_consensus(results, method='iterative')
            current = consensus_result.audio
            current_quality = quality_function(current)
            
            logger.debug(f"Iteration {iteration}: quality={current_quality:.4f}")
            
            # Check if target reached
            if current_quality >= target_quality:
                break
            
            # Evolve agents
            self._evolve_agents(results)
        
        final_quality = quality_function(current)
        improvement = final_quality - initial_quality
        
        logger.info(f"Optimization complete: quality={final_quality:.3f}, improvement={improvement:.3f}")
        
        return CollectiveOptimizationResult(
            audio=current.astype(np.float32),
            quality_score=final_quality,
            iterations=iteration + 1,
            consensus_score=consensus_result.consensus_score,
            improvement=improvement,
        )
    
    def _evolve_agents(self, results: List[Dict]):
        """Evolve agents based on results."""
        # Sort by quality
        sorted_results = sorted(results, key=lambda r: r['quality'], reverse=True)
        
        # Top 20% share knowledge
        n_top = max(1, len(sorted_results) // 5)
        top_results = sorted_results[:n_top]
        
        top_agents = [
            next(a for a in self.agents if a.agent_id == r['agent_id'])
            for r in top_results
        ]
        
        # Share to all
        for top_agent in top_agents:
            for agent in self.agents:
                if agent.agent_id != top_agent.agent_id:
                    if np.random.random() < 0.1:
                        agent.receive_knowledge(top_agent.knowledge)
        
        # Mutate bottom 20%
        bottom_results = sorted_results[-n_top:]
        for result in bottom_results:
            agent = next(a for a in self.agents if a.agent_id == result['agent_id'])
            for key in agent.knowledge.processing_rules:
                agent.knowledge.processing_rules[key] = np.random.uniform(0.3, 0.7)
    
    def _default_quality(self, audio: np.ndarray) -> float:
        """Default quality function."""
        if len(audio) == 0:
            return 0.0
        
        peak = np.max(np.abs(audio))
        rms = np.sqrt(np.mean(audio ** 2))
        
        peak_score = 1.0 if peak < 0.95 else max(0, 1 - (peak - 0.95) * 10)
        rms_score = min(1.0, rms / 0.1) if rms > 0.01 else 0.5
        
        # Phase coherence
        fft = np.fft.rfft(audio)
        phase = np.angle(fft)
        phase_diff = np.diff(phase)
        coherence = 1.0 - min(1.0, np.std(phase_diff) / np.pi)
        
        return (peak_score + rms_score + coherence) / 3

