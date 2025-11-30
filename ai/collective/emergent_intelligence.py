"""
Emergent Intelligence
Intelligence that emerges from the collective.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

from .swarm_agent import SwarmAgent

logger = logging.getLogger(__name__)


@dataclass
class EmergentBehavior:
    """An emergent behavior pattern."""
    behavior_id: str
    description: str
    pattern: np.ndarray
    strength: float
    contributing_agents: List[str]


class EmergentIntelligence:
    """
    Intelligence that emerges from collective behavior.
    
    - Patterns no individual agent would discover
    - Collective problem-solving
    - Emergent optimization strategies
    - Self-organizing behavior
    """
    
    def __init__(self):
        """Initialize emergent intelligence."""
        self.emergent_behaviors: List[EmergentBehavior] = []
        self.behavior_counter = 0
        
        logger.info("EmergentIntelligence initialized")
    
    def detect_emergence(
        self,
        agents: List[SwarmAgent],
        audio: np.ndarray,
    ) -> List[EmergentBehavior]:
        """Detect emergent behaviors from collective."""
        if len(agents) < 10:
            return []
        
        behaviors = []
        
        # Process audio with all agents
        results = []
        for agent in agents:
            processed = agent.process(audio)
            results.append({
                'agent': agent,
                'audio': processed,
                'quality': agent.evaluate_quality(processed),
            })
        
        # Cluster results to find emergent patterns
        clusters = self._cluster_results(results)
        
        for i, cluster in enumerate(clusters):
            if len(cluster) >= len(agents) * 0.1:  # At least 10% of agents
                self.behavior_counter += 1
                
                # Calculate cluster pattern
                pattern = np.mean([r['audio'] for r in cluster], axis=0)
                strength = np.mean([r['quality'] for r in cluster])
                
                behavior = EmergentBehavior(
                    behavior_id=f"emergent_{self.behavior_counter}",
                    description=f"Emergent pattern from {len(cluster)} agents",
                    pattern=pattern.astype(np.float32),
                    strength=strength,
                    contributing_agents=[r['agent'].agent_id for r in cluster],
                )
                
                behaviors.append(behavior)
                self.emergent_behaviors.append(behavior)
        
        logger.info(f"Detected {len(behaviors)} emergent behaviors")
        return behaviors
    
    def apply_emergence(
        self,
        audio: np.ndarray,
        behavior: EmergentBehavior,
        strength: float = 0.5,
    ) -> np.ndarray:
        """Apply emergent behavior to audio."""
        if len(behavior.pattern) != len(audio):
            return audio
        
        # Blend with emergent pattern
        result = (1 - strength) * audio + strength * behavior.pattern
        
        return result.astype(np.float32)
    
    def evolve_behaviors(self):
        """Evolve emergent behaviors."""
        if len(self.emergent_behaviors) < 2:
            return
        
        # Crossover between strong behaviors
        sorted_behaviors = sorted(
            self.emergent_behaviors,
            key=lambda b: b.strength,
            reverse=True
        )
        
        top_two = sorted_behaviors[:2]
        
        # Crossover
        min_len = min(len(top_two[0].pattern), len(top_two[1].pattern))
        crossover_point = min_len // 2
        
        new_pattern = np.concatenate([
            top_two[0].pattern[:crossover_point],
            top_two[1].pattern[crossover_point:min_len]
        ])
        
        self.behavior_counter += 1
        new_behavior = EmergentBehavior(
            behavior_id=f"emergent_{self.behavior_counter}",
            description="Evolved from crossover",
            pattern=new_pattern,
            strength=(top_two[0].strength + top_two[1].strength) / 2,
            contributing_agents=top_two[0].contributing_agents + top_two[1].contributing_agents,
        )
        
        self.emergent_behaviors.append(new_behavior)
        
        logger.info("Evolved new emergent behavior")
    
    def get_strongest_behavior(self) -> Optional[EmergentBehavior]:
        """Get strongest emergent behavior."""
        if not self.emergent_behaviors:
            return None
        
        return max(self.emergent_behaviors, key=lambda b: b.strength)
    
    def _cluster_results(
        self,
        results: List[Dict],
        threshold: float = 0.15,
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
            
            if cluster:
                clusters.append(cluster)
        
        return clusters

