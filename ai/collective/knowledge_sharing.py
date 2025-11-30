"""
Knowledge Sharing
Share knowledge across the collective network.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

from .swarm_agent import SwarmAgent

logger = logging.getLogger(__name__)


@dataclass
class SharedKnowledge:
    """Knowledge being shared."""
    source_agent: str
    knowledge_type: str
    content: Dict[str, Any]
    quality_score: float
    timestamp: float


class KnowledgeSharing:
    """
    Manage knowledge sharing across the network.
    
    - Peer-to-peer sharing
    - Broadcast to all
    - Selective sharing (top performers)
    - Knowledge versioning
    """
    
    def __init__(self):
        """Initialize knowledge sharing."""
        self.shared_knowledge: List[SharedKnowledge] = []
        self.sharing_history = []
        
        logger.info("KnowledgeSharing initialized")
    
    def share_peer_to_peer(
        self,
        source: SwarmAgent,
        target: SwarmAgent,
        blend_factor: float = 0.2,
    ):
        """Share knowledge between two agents."""
        target.receive_knowledge(source.knowledge)
        
        self.sharing_history.append({
            'type': 'peer_to_peer',
            'source': source.agent_id,
            'target': target.agent_id,
            'blend_factor': blend_factor,
        })
    
    def broadcast(
        self,
        source: SwarmAgent,
        targets: List[SwarmAgent],
    ):
        """Broadcast knowledge to all agents."""
        for target in targets:
            if target.agent_id != source.agent_id:
                target.receive_knowledge(source.knowledge)
        
        self.sharing_history.append({
            'type': 'broadcast',
            'source': source.agent_id,
            'num_targets': len(targets),
        })
        
        logger.info(f"Broadcast from {source.agent_id} to {len(targets)} agents")
    
    def share_top_performers(
        self,
        agents: List[SwarmAgent],
        top_percent: float = 0.1,
    ):
        """Share knowledge from top performers."""
        sorted_agents = sorted(agents, key=lambda a: a.quality_score, reverse=True)
        n_top = max(1, int(len(agents) * top_percent))
        
        top_agents = sorted_agents[:n_top]
        rest_agents = sorted_agents[n_top:]
        
        for top_agent in top_agents:
            for agent in rest_agents:
                agent.receive_knowledge(top_agent.knowledge)
        
        self.sharing_history.append({
            'type': 'top_performers',
            'num_sources': n_top,
            'num_targets': len(rest_agents),
        })
        
        logger.info(f"Shared from {n_top} top performers to {len(rest_agents)} agents")
    
    def aggregate_shared_knowledge(
        self,
        agents: List[SwarmAgent],
    ) -> Dict[str, Any]:
        """Aggregate all shared knowledge."""
        if not agents:
            return {}
        
        # Aggregate processing rules
        aggregated_rules = {}
        for key in agents[0].knowledge.processing_rules:
            values = [a.knowledge.processing_rules[key] for a in agents]
            weights = [a.quality_score for a in agents]
            total_weight = sum(weights)
            if total_weight > 0:
                aggregated_rules[key] = sum(v * w for v, w in zip(values, weights)) / total_weight
        
        return {
            'processing_rules': aggregated_rules,
            'total_agents': len(agents),
            'avg_quality': np.mean([a.quality_score for a in agents]),
        }
    
    def get_sharing_stats(self) -> Dict[str, Any]:
        """Get sharing statistics."""
        if not self.sharing_history:
            return {'total_shares': 0}
        
        return {
            'total_shares': len(self.sharing_history),
            'peer_to_peer': sum(1 for h in self.sharing_history if h['type'] == 'peer_to_peer'),
            'broadcasts': sum(1 for h in self.sharing_history if h['type'] == 'broadcast'),
            'top_performer_shares': sum(1 for h in self.sharing_history if h['type'] == 'top_performers'),
        }

