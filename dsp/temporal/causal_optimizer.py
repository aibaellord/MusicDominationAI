"""
Causal Optimizer
Optimize cause-effect relationships in audio.

Ensures every cause leads to optimal effect.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
import logging

logger = logging.getLogger(__name__)


@dataclass
class CausalRelation:
    """A cause-effect relationship."""
    cause_index: int
    effect_index: int
    strength: float  # How strongly cause affects effect
    delay_samples: int  # Delay between cause and effect


@dataclass
class CausalGraph:
    """Graph of causal relationships."""
    relations: List[CausalRelation]
    nodes: int  # Number of nodes (samples)
    adjacency: np.ndarray  # Adjacency matrix
    
    def get_causes(self, effect_idx: int) -> List[CausalRelation]:
        """Get all causes for an effect."""
        return [r for r in self.relations if r.effect_index == effect_idx]
    
    def get_effects(self, cause_idx: int) -> List[CausalRelation]:
        """Get all effects of a cause."""
        return [r for r in self.relations if r.cause_index == cause_idx]


@dataclass
class CausalOptimizationResult:
    """Result of causal optimization."""
    audio: np.ndarray
    graph: CausalGraph
    optimization_score: float
    paths_optimized: int


class CausalOptimizer:
    """
    Optimize cause-effect relationships in audio.
    
    In audio:
    - Sample i causes sample i+1
    - Frequency f causes harmonic 2f
    - Transients cause decay
    - Attack causes sustain
    
    Optimizing causality ensures every cause leads to optimal effect.
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Causal Optimizer."""
        self.sr = sr
        
        logger.info("CausalOptimizer initialized")
    
    def build_causal_graph(
        self,
        audio: np.ndarray,
        granularity: int = 256,
    ) -> CausalGraph:
        """
        Build causal graph from audio.
        
        Args:
            audio: Input audio
            granularity: Granularity of causal analysis
            
        Returns:
            CausalGraph representing causality
        """
        # Use block-level causality for efficiency
        n_blocks = len(audio) // granularity
        
        relations = []
        
        for i in range(n_blocks - 1):
            start_i = i * granularity
            end_i = start_i + granularity
            
            start_j = (i + 1) * granularity
            end_j = start_j + granularity
            
            block_i = audio[start_i:end_i]
            block_j = audio[start_j:end_j]
            
            # Calculate causal strength (correlation)
            if np.std(block_i) > 0 and np.std(block_j) > 0:
                correlation = np.corrcoef(block_i, block_j)[0, 1]
                strength = abs(correlation) if not np.isnan(correlation) else 0
            else:
                strength = 0
            
            relation = CausalRelation(
                cause_index=i,
                effect_index=i + 1,
                strength=strength,
                delay_samples=granularity,
            )
            relations.append(relation)
        
        # Build adjacency matrix
        adjacency = np.zeros((n_blocks, n_blocks))
        for r in relations:
            adjacency[r.cause_index, r.effect_index] = r.strength
        
        return CausalGraph(
            relations=relations,
            nodes=n_blocks,
            adjacency=adjacency,
        )
    
    def optimize_causality(
        self,
        audio: np.ndarray,
        target_strength: float = 0.9,
    ) -> CausalOptimizationResult:
        """
        Optimize causal relationships for target strength.
        
        Args:
            audio: Input audio
            target_strength: Target causal strength
            
        Returns:
            CausalOptimizationResult with optimized audio
        """
        logger.info("Optimizing causality...")
        
        # Build causal graph
        granularity = 256
        graph = self.build_causal_graph(audio, granularity)
        
        optimized = audio.copy()
        paths_optimized = 0
        
        # Optimize each causal relationship
        for relation in graph.relations:
            if relation.strength < target_strength:
                # Strengthen the causal relationship
                start_cause = relation.cause_index * granularity
                end_cause = start_cause + granularity
                
                start_effect = relation.effect_index * granularity
                end_effect = start_effect + granularity
                
                # Make effect more correlated with cause
                cause_block = optimized[start_cause:end_cause]
                effect_block = optimized[start_effect:end_effect]
                
                # Blend effect toward cause pattern
                blend = target_strength - relation.strength
                optimized[start_effect:end_effect] = (
                    (1 - blend * 0.3) * effect_block + 
                    blend * 0.3 * cause_block
                )
                
                paths_optimized += 1
        
        # Recalculate optimization score
        new_graph = self.build_causal_graph(optimized, granularity)
        avg_strength = np.mean([r.strength for r in new_graph.relations])
        
        logger.info(f"Causality optimized: paths={paths_optimized}, score={avg_strength:.3f}")
        
        return CausalOptimizationResult(
            audio=optimized.astype(np.float32),
            graph=new_graph,
            optimization_score=avg_strength,
            paths_optimized=paths_optimized,
        )
    
    def find_optimal_paths(
        self,
        graph: CausalGraph,
        threshold: float = 0.5,
    ) -> List[List[int]]:
        """
        Find optimal causal paths through the graph.
        
        Args:
            graph: Causal graph
            threshold: Minimum strength threshold
            
        Returns:
            List of paths (each path is list of node indices)
        """
        paths = []
        
        # Find strong paths using greedy approach
        visited = set()
        
        for start_node in range(graph.nodes):
            if start_node in visited:
                continue
            
            path = [start_node]
            current = start_node
            
            while True:
                # Find strongest outgoing edge
                effects = graph.get_effects(current)
                strong_effects = [e for e in effects if e.strength >= threshold]
                
                if not strong_effects:
                    break
                
                best_effect = max(strong_effects, key=lambda e: e.strength)
                next_node = best_effect.effect_index
                
                if next_node in visited:
                    break
                
                path.append(next_node)
                visited.add(next_node)
                current = next_node
            
            if len(path) > 1:
                paths.append(path)
        
        return paths
    
    def optimize_along_paths(
        self,
        audio: np.ndarray,
        paths: List[List[int]],
        granularity: int = 256,
    ) -> np.ndarray:
        """
        Optimize audio along causal paths.
        
        Args:
            audio: Input audio
            paths: Causal paths to optimize
            granularity: Block granularity
            
        Returns:
            Optimized audio
        """
        optimized = audio.copy()
        
        for path in paths:
            if len(path) < 2:
                continue
            
            # Get reference block (first in path)
            ref_start = path[0] * granularity
            ref_end = ref_start + granularity
            reference = optimized[ref_start:ref_end]
            
            # Propagate pattern along path
            for i, node in enumerate(path[1:], 1):
                block_start = node * granularity
                block_end = block_start + granularity
                
                if block_end > len(optimized):
                    break
                
                current = optimized[block_start:block_end]
                
                # Decay factor along path
                decay = 0.95 ** i
                
                # Blend with reference pattern
                blend = 0.2 * decay
                optimized[block_start:block_end] = (
                    (1 - blend) * current + blend * reference
                )
        
        return optimized.astype(np.float32)

