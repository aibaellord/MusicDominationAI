"""
Swarm Consensus
Reach optimal consensus from swarm results.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ConsensusResult:
    """Result of consensus process."""
    audio: np.ndarray
    consensus_score: float
    method_used: str
    iterations: int


class SwarmConsensus:
    """
    Reach optimal consensus from swarm results.
    
    Methods:
    - Weighted voting
    - Iterative refinement
    - Quality-gated fusion
    - Emergent selection
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize consensus engine."""
        self.sr = sr
        
        logger.info("SwarmConsensus initialized")
    
    def reach_consensus(
        self,
        results: List[Dict[str, Any]],
        method: str = 'iterative',
    ) -> ConsensusResult:
        """
        Reach consensus from results.
        
        Args:
            results: List of {audio, quality, agent_id}
            method: 'weighted', 'iterative', 'quality_gated', 'emergent'
            
        Returns:
            ConsensusResult
        """
        if not results:
            return ConsensusResult(
                audio=np.array([]),
                consensus_score=0.0,
                method_used=method,
                iterations=0,
            )
        
        if method == 'weighted':
            return self._weighted_consensus(results)
        elif method == 'iterative':
            return self._iterative_consensus(results)
        elif method == 'quality_gated':
            return self._quality_gated_consensus(results)
        elif method == 'emergent':
            return self._emergent_consensus(results)
        else:
            return self._weighted_consensus(results)
    
    def _weighted_consensus(self, results: List[Dict]) -> ConsensusResult:
        """Quality-weighted consensus."""
        total_weight = sum(r['quality'] for r in results)
        
        if total_weight == 0:
            return ConsensusResult(
                audio=results[0]['audio'],
                consensus_score=0.0,
                method_used='weighted',
                iterations=1,
            )
        
        consensus = np.zeros_like(results[0]['audio'], dtype=np.float64)
        
        for result in results:
            weight = result['quality'] / total_weight
            consensus += weight * result['audio']
        
        consensus_score = self._calculate_consensus_score(results)
        
        return ConsensusResult(
            audio=consensus.astype(np.float32),
            consensus_score=consensus_score,
            method_used='weighted',
            iterations=1,
        )
    
    def _iterative_consensus(self, results: List[Dict]) -> ConsensusResult:
        """Iteratively refine consensus."""
        # Start with weighted average
        current = self._weighted_consensus(results).audio
        
        iterations = 0
        max_iterations = 10
        target_score = 0.9
        
        for i in range(max_iterations):
            iterations += 1
            
            # Calculate distance from consensus for each result
            distances = []
            for result in results:
                dist = np.mean(np.abs(result['audio'] - current))
                distances.append(dist)
            
            # Re-weight based on proximity to consensus
            proximity_weights = 1 / (np.array(distances) + 1e-10)
            quality_weights = np.array([r['quality'] for r in results])
            combined_weights = proximity_weights * quality_weights
            combined_weights /= np.sum(combined_weights)
            
            # New consensus
            new_consensus = np.zeros_like(current)
            for result, weight in zip(results, combined_weights):
                new_consensus += weight * result['audio']
            
            # Check convergence
            change = np.mean(np.abs(new_consensus - current))
            current = new_consensus
            
            if change < 0.001:
                break
        
        consensus_score = self._calculate_consensus_score(results, current)
        
        return ConsensusResult(
            audio=current.astype(np.float32),
            consensus_score=consensus_score,
            method_used='iterative',
            iterations=iterations,
        )
    
    def _quality_gated_consensus(self, results: List[Dict]) -> ConsensusResult:
        """Only include high-quality results."""
        # Filter to top 20%
        sorted_results = sorted(results, key=lambda r: r['quality'], reverse=True)
        n_top = max(1, len(results) // 5)
        top_results = sorted_results[:n_top]
        
        return self._weighted_consensus(top_results)
    
    def _emergent_consensus(self, results: List[Dict]) -> ConsensusResult:
        """Let consensus emerge naturally."""
        # Cluster similar results
        clusters = self._cluster_results(results)
        
        # Find largest cluster
        largest_cluster = max(clusters, key=len)
        
        # Consensus from largest cluster
        return self._weighted_consensus(largest_cluster)
    
    def _cluster_results(
        self,
        results: List[Dict],
        threshold: float = 0.1,
    ) -> List[List[Dict]]:
        """Cluster similar results."""
        clusters = []
        used = set()
        
        for i, result in enumerate(results):
            if i in used:
                continue
            
            cluster = [result]
            used.add(i)
            
            for j, other in enumerate(results):
                if j in used:
                    continue
                
                # Calculate similarity
                diff = np.mean(np.abs(result['audio'] - other['audio']))
                if diff < threshold:
                    cluster.append(other)
                    used.add(j)
            
            clusters.append(cluster)
        
        return clusters
    
    def _calculate_consensus_score(
        self,
        results: List[Dict],
        consensus: Optional[np.ndarray] = None,
    ) -> float:
        """Calculate consensus score."""
        if len(results) < 2:
            return 1.0
        
        if consensus is None:
            # Calculate average
            consensus = np.mean([r['audio'] for r in results], axis=0)
        
        # Average distance from consensus
        distances = [np.mean(np.abs(r['audio'] - consensus)) for r in results]
        avg_distance = np.mean(distances)
        
        # Convert to score (lower distance = higher score)
        score = 1 / (1 + avg_distance * 10)
        
        return score

