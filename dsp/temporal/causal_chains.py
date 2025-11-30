"""
Causal Chains
Build and optimize causal chains in audio.

Causal chains represent connected cause-effect sequences.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
import logging

from .causal_optimizer import CausalGraph, CausalRelation

logger = logging.getLogger(__name__)


@dataclass
class CausalPath:
    """A path through the causal graph."""
    nodes: List[int]
    total_strength: float
    avg_strength: float
    length: int
    
    @property
    def is_strong(self) -> bool:
        return self.avg_strength > 0.7


@dataclass
class CausalChain:
    """A chain of causal relationships."""
    chain_id: str
    paths: List[CausalPath]
    dominant_path: CausalPath
    coherence: float  # How coherent the chain is


class CausalChainBuilder:
    """
    Build optimal causal chains.
    
    Identifies and optimizes causal chains for:
    - Transient -> Decay
    - Attack -> Sustain -> Release
    - Harmonic -> Harmonic
    - Pattern -> Repeat
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Causal Chain Builder."""
        self.sr = sr
        self.chain_counter = 0
        
        logger.info("CausalChainBuilder initialized")
    
    def build_chains(
        self,
        graph: CausalGraph,
        min_path_length: int = 3,
    ) -> List[CausalChain]:
        """
        Build causal chains from graph.
        
        Args:
            graph: Causal graph
            min_path_length: Minimum path length
            
        Returns:
            List of causal chains
        """
        chains = []
        
        # Find all paths through the graph
        paths = self._find_all_paths(graph, min_path_length)
        
        # Group paths into chains
        chain_groups = self._group_into_chains(paths)
        
        for group in chain_groups:
            if not group:
                continue
            
            self.chain_counter += 1
            
            # Find dominant path (highest strength)
            dominant = max(group, key=lambda p: p.total_strength)
            
            # Calculate coherence (how similar paths are)
            coherence = self._calculate_chain_coherence(group)
            
            chain = CausalChain(
                chain_id=f"chain_{self.chain_counter}",
                paths=group,
                dominant_path=dominant,
                coherence=coherence,
            )
            chains.append(chain)
        
        logger.info(f"Built {len(chains)} causal chains")
        return chains
    
    def optimize_chain(
        self,
        audio: np.ndarray,
        chain: CausalChain,
        granularity: int = 256,
    ) -> np.ndarray:
        """
        Optimize audio along a causal chain.
        
        Args:
            audio: Input audio
            chain: Causal chain to optimize
            granularity: Block granularity
            
        Returns:
            Optimized audio
        """
        optimized = audio.copy()
        
        # Optimize along dominant path
        path = chain.dominant_path
        
        if len(path.nodes) < 2:
            return optimized
        
        # Reference block (strongest in chain)
        ref_idx = path.nodes[0]
        ref_start = ref_idx * granularity
        ref_end = ref_start + granularity
        
        if ref_end > len(audio):
            return optimized
        
        reference = audio[ref_start:ref_end]
        
        # Propagate optimized pattern
        for i, node in enumerate(path.nodes[1:], 1):
            block_start = node * granularity
            block_end = block_start + granularity
            
            if block_end > len(optimized):
                break
            
            current = optimized[block_start:block_end]
            
            # Progressive blend based on chain coherence
            blend = 0.3 * chain.coherence * (0.9 ** i)
            
            optimized[block_start:block_end] = (
                (1 - blend) * current + blend * reference
            )
        
        return optimized.astype(np.float32)
    
    def _find_all_paths(
        self,
        graph: CausalGraph,
        min_length: int,
    ) -> List[CausalPath]:
        """Find all paths through the graph."""
        paths = []
        
        for start in range(graph.nodes):
            # BFS to find paths
            queue = [([start], 0.0)]
            
            while queue:
                current_path, current_strength = queue.pop(0)
                current_node = current_path[-1]
                
                # Get outgoing edges
                effects = graph.get_effects(current_node)
                
                if not effects:
                    # End of path
                    if len(current_path) >= min_length:
                        paths.append(CausalPath(
                            nodes=current_path,
                            total_strength=current_strength,
                            avg_strength=current_strength / (len(current_path) - 1) if len(current_path) > 1 else 0,
                            length=len(current_path),
                        ))
                    continue
                
                for effect in effects:
                    next_node = effect.effect_index
                    
                    # Avoid cycles
                    if next_node in current_path:
                        continue
                    
                    new_path = current_path + [next_node]
                    new_strength = current_strength + effect.strength
                    
                    if len(new_path) < 20:  # Limit path length
                        queue.append((new_path, new_strength))
                    
                    # Also record current path if long enough
                    if len(current_path) >= min_length:
                        paths.append(CausalPath(
                            nodes=current_path,
                            total_strength=current_strength,
                            avg_strength=current_strength / (len(current_path) - 1) if len(current_path) > 1 else 0,
                            length=len(current_path),
                        ))
        
        return paths
    
    def _group_into_chains(
        self,
        paths: List[CausalPath],
    ) -> List[List[CausalPath]]:
        """Group similar paths into chains."""
        if not paths:
            return []
        
        # Group by starting node
        groups: Dict[int, List[CausalPath]] = {}
        
        for path in paths:
            start = path.nodes[0]
            if start not in groups:
                groups[start] = []
            groups[start].append(path)
        
        return list(groups.values())
    
    def _calculate_chain_coherence(
        self,
        paths: List[CausalPath],
    ) -> float:
        """Calculate coherence of a chain."""
        if len(paths) < 2:
            return 1.0
        
        # Coherence based on path similarity
        strengths = [p.avg_strength for p in paths]
        
        if np.std(strengths) == 0:
            return 1.0
        
        # Low variance = high coherence
        coherence = 1 - min(1.0, np.std(strengths) / np.mean(strengths))
        
        return coherence

