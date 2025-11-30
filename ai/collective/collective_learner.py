"""
Collective Learner
Learn from all agents in the collective.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
import logging

from .swarm_agent import SwarmAgent, AgentKnowledge

logger = logging.getLogger(__name__)


@dataclass
class CollectiveKnowledge:
    """Knowledge of the entire collective."""
    processing_rules: Dict[str, float]
    quality_preferences: Dict[str, float]
    learned_patterns: Dict[str, np.ndarray]
    total_experience: int
    successful_strategies: List[Dict[str, Any]]


class CollectiveLearner:
    """
    Learn from the entire collective.
    
    - Aggregate individual learning
    - Find collective patterns
    - Distill best practices
    - Evolve collective knowledge
    """
    
    def __init__(self):
        """Initialize collective learner."""
        self.collective_knowledge = CollectiveKnowledge(
            processing_rules={},
            quality_preferences={},
            learned_patterns={},
            total_experience=0,
            successful_strategies=[],
        )
        
        self.learning_history = []
        
        logger.info("CollectiveLearner initialized")
    
    def learn_from_agents(self, agents: List[SwarmAgent]):
        """Learn from all agents."""
        if not agents:
            return
        
        # Aggregate processing rules
        for key in agents[0].knowledge.processing_rules:
            values = [a.knowledge.processing_rules[key] for a in agents]
            weights = [a.quality_score for a in agents]
            
            # Weighted average by quality
            total_weight = sum(weights)
            if total_weight > 0:
                weighted_avg = sum(v * w for v, w in zip(values, weights)) / total_weight
                self.collective_knowledge.processing_rules[key] = weighted_avg
        
        # Aggregate quality preferences
        for key in agents[0].knowledge.quality_preferences:
            values = [a.knowledge.quality_preferences[key] for a in agents]
            self.collective_knowledge.quality_preferences[key] = np.mean(values)
        
        # Total experience
        self.collective_knowledge.total_experience = sum(
            a.knowledge.experience_count for a in agents
        )
        
        # Find successful strategies
        top_agents = sorted(agents, key=lambda a: a.quality_score, reverse=True)[:10]
        self.collective_knowledge.successful_strategies = [
            {
                'agent_id': a.agent_id,
                'quality': a.quality_score,
                'rules': a.knowledge.processing_rules.copy(),
            }
            for a in top_agents
        ]
        
        # Record learning
        self.learning_history.append({
            'num_agents': len(agents),
            'avg_quality': np.mean([a.quality_score for a in agents]),
            'best_quality': max(a.quality_score for a in agents),
            'total_experience': self.collective_knowledge.total_experience,
        })
        
        logger.info(f"Learned from {len(agents)} agents")
    
    def get_best_strategy(self) -> Dict[str, float]:
        """Get best processing strategy."""
        if not self.collective_knowledge.successful_strategies:
            return self.collective_knowledge.processing_rules.copy()
        
        best = self.collective_knowledge.successful_strategies[0]
        return best['rules']
    
    def distribute_knowledge(self, agents: List[SwarmAgent]):
        """Distribute collective knowledge to agents."""
        knowledge_dict = {
            'processing_rules': self.collective_knowledge.processing_rules,
            'quality_preferences': self.collective_knowledge.quality_preferences,
        }
        
        for agent in agents:
            agent.receive_collective_knowledge(knowledge_dict)
        
        logger.info(f"Distributed knowledge to {len(agents)} agents")
    
    def evolve_knowledge(self, mutation_rate: float = 0.05):
        """Evolve collective knowledge."""
        # Mutate processing rules slightly
        for key in self.collective_knowledge.processing_rules:
            if np.random.random() < mutation_rate:
                self.collective_knowledge.processing_rules[key] += np.random.normal(0, 0.05)
                self.collective_knowledge.processing_rules[key] = np.clip(
                    self.collective_knowledge.processing_rules[key], 0, 1
                )
        
        logger.info("Evolved collective knowledge")
    
    def get_learning_progress(self) -> Dict[str, Any]:
        """Get learning progress."""
        if not self.learning_history:
            return {'progress': 0, 'trend': 'unknown'}
        
        recent = self.learning_history[-10:]
        qualities = [h['avg_quality'] for h in recent]
        
        if len(qualities) >= 2:
            trend = 'improving' if qualities[-1] > qualities[0] else 'declining'
        else:
            trend = 'stable'
        
        return {
            'iterations': len(self.learning_history),
            'current_avg_quality': qualities[-1] if qualities else 0,
            'trend': trend,
            'total_experience': self.collective_knowledge.total_experience,
            'num_strategies': len(self.collective_knowledge.successful_strategies),
        }

