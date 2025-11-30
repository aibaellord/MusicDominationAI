"""
Swarm Coordinator
Coordinate thousands of agents for optimal processing.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor
import logging

from .swarm_agent import SwarmAgent, AgentState

logger = logging.getLogger(__name__)


@dataclass
class SwarmConfig:
    """Configuration for the swarm."""
    num_agents: int = 1000
    max_parallel: int = 16
    consensus_threshold: float = 0.8
    knowledge_sharing_rate: float = 0.1


@dataclass
class SwarmResult:
    """Result of swarm processing."""
    audio: np.ndarray
    consensus_score: float
    participating_agents: int
    best_agent_id: str
    quality_distribution: Dict[str, float]


class SwarmCoordinator:
    """
    Coordinate swarm of agents.
    
    - Spawn thousands of agents
    - Assign tasks
    - Gather results
    - Reach consensus
    - Coordinate learning
    """
    
    def __init__(self, config: Optional[SwarmConfig] = None, sr: int = 44100):
        """Initialize swarm coordinator."""
        self.config = config or SwarmConfig()
        self.sr = sr
        
        # Create agent swarm
        self.agents: List[SwarmAgent] = []
        self._spawn_agents()
        
        logger.info(f"SwarmCoordinator initialized with {len(self.agents)} agents")
    
    def _spawn_agents(self):
        """Spawn all agents."""
        for i in range(self.config.num_agents):
            agent = SwarmAgent(
                agent_id=f"agent_{i:04d}",
                sr=self.sr
            )
            
            # Randomize initial knowledge for diversity
            for key in agent.knowledge.processing_rules:
                agent.knowledge.processing_rules[key] = np.random.uniform(0.3, 0.7)
            
            self.agents.append(agent)
    
    def process_swarm(self, audio: np.ndarray) -> SwarmResult:
        """Process audio with entire swarm."""
        logger.info("Processing with swarm...")
        
        results = []
        
        # Process with each agent in parallel
        with ThreadPoolExecutor(max_workers=self.config.max_parallel) as executor:
            futures = []
            for agent in self.agents:
                future = executor.submit(self._agent_process, agent, audio)
                futures.append((agent.agent_id, future))
            
            for agent_id, future in futures:
                try:
                    processed, quality = future.result()
                    results.append({
                        'agent_id': agent_id,
                        'audio': processed,
                        'quality': quality,
                    })
                except Exception as e:
                    logger.warning(f"Agent {agent_id} failed: {e}")
        
        if not results:
            return SwarmResult(
                audio=audio,
                consensus_score=0.0,
                participating_agents=0,
                best_agent_id='',
                quality_distribution={},
            )
        
        # Find best result
        best = max(results, key=lambda r: r['quality'])
        
        # Calculate consensus
        consensus = self._calculate_consensus(results)
        
        # Quality distribution
        quality_dist = {r['agent_id']: r['quality'] for r in results}
        
        logger.info(f"Swarm processing complete: best={best['agent_id']}, consensus={consensus:.3f}")
        
        return SwarmResult(
            audio=best['audio'],
            consensus_score=consensus,
            participating_agents=len(results),
            best_agent_id=best['agent_id'],
            quality_distribution=quality_dist,
        )
    
    def reach_consensus(self, results: List[Dict]) -> np.ndarray:
        """Reach consensus among agents."""
        if not results:
            return np.array([])
        
        # Weight by quality
        total_weight = sum(r['quality'] for r in results)
        
        consensus = np.zeros_like(results[0]['audio'], dtype=np.float64)
        
        for result in results:
            weight = result['quality'] / (total_weight + 1e-10)
            consensus += weight * result['audio']
        
        return consensus.astype(np.float32)
    
    def share_knowledge(self):
        """Coordinate knowledge sharing among agents."""
        # Top performers share knowledge
        sorted_agents = sorted(self.agents, key=lambda a: a.quality_score, reverse=True)
        top_10_percent = sorted_agents[:max(1, len(sorted_agents) // 10)]
        
        # Share to all agents
        for top_agent in top_10_percent:
            for agent in self.agents:
                if np.random.random() < self.config.knowledge_sharing_rate:
                    agent.receive_knowledge(top_agent.knowledge)
    
    def get_collective_knowledge(self) -> Dict[str, Any]:
        """Get collective knowledge from all agents."""
        # Average processing rules
        avg_rules = {}
        for key in self.agents[0].knowledge.processing_rules:
            values = [a.knowledge.processing_rules[key] for a in self.agents]
            avg_rules[key] = np.mean(values)
        
        # Average preferences
        avg_prefs = {}
        for key in self.agents[0].knowledge.quality_preferences:
            values = [a.knowledge.quality_preferences[key] for a in self.agents]
            avg_prefs[key] = np.mean(values)
        
        return {
            'processing_rules': avg_rules,
            'quality_preferences': avg_prefs,
            'total_experience': sum(a.knowledge.experience_count for a in self.agents),
            'avg_quality': np.mean([a.quality_score for a in self.agents]),
        }
    
    def get_swarm_state(self) -> Dict[str, Any]:
        """Get state of the entire swarm."""
        states = [a.get_state() for a in self.agents]
        
        return {
            'num_agents': len(self.agents),
            'active_agents': sum(1 for s in states if s.is_active),
            'avg_quality': np.mean([s.quality_score for s in states]),
            'quality_std': np.std([s.quality_score for s in states]),
            'top_agent': max(states, key=lambda s: s.quality_score).agent_id,
        }
    
    def _agent_process(
        self,
        agent: SwarmAgent,
        audio: np.ndarray
    ) -> tuple:
        """Process with single agent."""
        processed = agent.process(audio)
        quality = agent.evaluate_quality(processed)
        return processed, quality
    
    def _calculate_consensus(self, results: List[Dict]) -> float:
        """Calculate consensus score."""
        if len(results) < 2:
            return 1.0
        
        qualities = [r['quality'] for r in results]
        
        # Low variance = high consensus
        std = np.std(qualities)
        mean = np.mean(qualities)
        
        if mean == 0:
            return 0.0
        
        cv = std / mean  # Coefficient of variation
        consensus = max(0, 1 - cv)
        
        return consensus

