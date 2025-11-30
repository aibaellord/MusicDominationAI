"""
Collective Intelligence Engine
Master engine integrating all collective intelligence components.

NO COMPETITOR HAS SWARM INTELLIGENCE. THIS SURPASSES EVERYTHING.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
import logging

from .swarm_agent import SwarmAgent
from .swarm_coordinator import SwarmCoordinator, SwarmConfig
from .swarm_consensus import SwarmConsensus
from .collective_learner import CollectiveLearner
from .knowledge_sharing import KnowledgeSharing
from .emergent_intelligence import EmergentIntelligence
from .distributed_processor import DistributedProcessor
from .network_topology import NetworkTopology
from .collective_optimization import CollectiveOptimization

logger = logging.getLogger(__name__)


@dataclass
class CollectiveIntelligenceResult:
    """Complete result of collective intelligence processing."""
    audio: np.ndarray
    quality_score: float
    consensus_score: float
    emergent_behaviors_detected: int
    agents_participated: int
    processing_stages: List[str]
    stage_metrics: Dict[str, Dict[str, float]]
    metadata: Dict[str, Any] = field(default_factory=dict)


class CollectiveIntelligenceEngine:
    """
    Master Collective Intelligence Engine.
    
    Integrates all collective intelligence:
    - Swarm of 1000+ agents
    - Swarm coordination
    - Consensus reaching
    - Collective learning
    - Knowledge sharing
    - Emergent intelligence
    - Distributed processing
    - Network topology management
    - Collective optimization
    
    COMPETITIVE ADVANTAGES:
    1. Swarm Intelligence - 1000+ agents working together
    2. Emergent Behaviors - Patterns no individual would find
    3. Collective Learning - Learn from all experience
    4. Distributed Processing - Scale infinitely
    5. Network Intelligence - Topology-aware processing
    
    Result: Intelligence beyond any individual - collective wisdom.
    """
    
    def __init__(
        self,
        sr: int = 44100,
        num_agents: int = 1000,
        num_nodes: int = 16,
    ):
        """
        Initialize Collective Intelligence Engine.
        
        Args:
            sr: Sample rate
            num_agents: Number of swarm agents
            num_nodes: Number of processing nodes
        """
        self.sr = sr
        self.num_agents = num_agents
        
        # Initialize all components
        self.coordinator = SwarmCoordinator(
            config=SwarmConfig(num_agents=num_agents),
            sr=sr
        )
        self.consensus = SwarmConsensus(sr=sr)
        self.learner = CollectiveLearner()
        self.knowledge_sharing = KnowledgeSharing()
        self.emergent = EmergentIntelligence()
        self.distributed = DistributedProcessor(sr=sr, num_nodes=num_nodes)
        self.topology = NetworkTopology(num_nodes=num_agents)
        self.optimizer = CollectiveOptimization(sr=sr, num_agents=min(100, num_agents))
        
        # Create network topology
        self.topology.create_mesh()
        
        logger.info(f"CollectiveIntelligenceEngine initialized: {num_agents} agents, {num_nodes} nodes")
    
    def process(
        self,
        audio: np.ndarray,
        mode: str = 'full',
        target_quality: float = 0.95,
    ) -> CollectiveIntelligenceResult:
        """
        Process audio through complete collective intelligence pipeline.
        
        Args:
            audio: Input audio
            mode: 'light', 'standard', 'full', 'maximum'
            target_quality: Target quality score
            
        Returns:
            CollectiveIntelligenceResult
        """
        logger.info(f"Starting collective intelligence processing: mode={mode}")
        
        stages = []
        metrics = {}
        
        current_audio = audio.copy()
        
        # Stage 1: Distributed processing
        logger.info("Stage 1: Distributed processing...")
        dist_result = self.distributed.process_distributed(
            current_audio,
            strategy='specialized' if mode == 'light' else 'parallel'
        )
        current_audio = dist_result.audio
        stages.append('distributed')
        metrics['distributed'] = {
            'nodes_used': dist_result.nodes_used,
            'quality': dist_result.quality_score,
        }
        
        # Stage 2: Swarm processing
        if mode != 'light':
            logger.info("Stage 2: Swarm processing...")
            swarm_result = self.coordinator.process_swarm(current_audio)
            current_audio = swarm_result.audio
            stages.append('swarm')
            metrics['swarm'] = {
                'participating_agents': swarm_result.participating_agents,
                'consensus_score': swarm_result.consensus_score,
            }
        
        # Stage 3: Consensus reaching
        if mode in ['full', 'maximum']:
            logger.info("Stage 3: Reaching consensus...")
            # Collect results from agents
            agent_results = []
            for agent in self.coordinator.agents[:100]:  # Sample
                processed = agent.process(current_audio)
                quality = agent.evaluate_quality(processed)
                agent_results.append({
                    'agent_id': agent.agent_id,
                    'audio': processed,
                    'quality': quality,
                })
            
            consensus_result = self.consensus.reach_consensus(
                agent_results,
                method='iterative'
            )
            current_audio = consensus_result.audio
            stages.append('consensus')
            metrics['consensus'] = {
                'consensus_score': consensus_result.consensus_score,
                'iterations': consensus_result.iterations,
            }
        
        # Stage 4: Collective learning
        logger.info("Stage 4: Collective learning...")
        self.learner.learn_from_agents(self.coordinator.agents)
        
        # Distribute knowledge back
        self.learner.distribute_knowledge(self.coordinator.agents)
        stages.append('learning')
        metrics['learning'] = self.learner.get_learning_progress()
        
        # Stage 5: Emergent intelligence
        if mode in ['full', 'maximum']:
            logger.info("Stage 5: Detecting emergent behaviors...")
            behaviors = self.emergent.detect_emergence(
                self.coordinator.agents[:100],
                current_audio
            )
            
            if behaviors:
                strongest = self.emergent.get_strongest_behavior()
                if strongest:
                    current_audio = self.emergent.apply_emergence(
                        current_audio,
                        strongest,
                        strength=0.3
                    )
            
            stages.append('emergent')
            metrics['emergent'] = {
                'behaviors_detected': len(behaviors),
                'strongest_behavior_strength': strongest.strength if strongest else 0,
            }
        
        # Stage 6: Collective optimization
        if mode == 'maximum':
            logger.info("Stage 6: Collective optimization...")
            opt_result = self.optimizer.optimize(
                current_audio,
                max_iterations=10,
                target_quality=target_quality,
            )
            current_audio = opt_result.audio
            stages.append('optimization')
            metrics['optimization'] = {
                'iterations': opt_result.iterations,
                'quality': opt_result.quality_score,
                'improvement': opt_result.improvement,
            }
        
        # Stage 7: Knowledge sharing
        logger.info("Stage 7: Knowledge sharing...")
        self.knowledge_sharing.share_top_performers(self.coordinator.agents)
        stages.append('knowledge_sharing')
        metrics['sharing'] = self.knowledge_sharing.get_sharing_stats()
        
        # Calculate final scores
        final_quality = self._calculate_quality(current_audio)
        swarm_state = self.coordinator.get_swarm_state()
        
        logger.info(f"Collective intelligence complete: quality={final_quality:.3f}")
        
        return CollectiveIntelligenceResult(
            audio=current_audio.astype(np.float32),
            quality_score=final_quality,
            consensus_score=metrics.get('consensus', {}).get('consensus_score', 0),
            emergent_behaviors_detected=len(self.emergent.emergent_behaviors),
            agents_participated=swarm_state['active_agents'],
            processing_stages=stages,
            stage_metrics=metrics,
            metadata={
                'mode': mode,
                'target_quality': target_quality,
                'swarm_state': swarm_state,
                'topology_stats': self.topology.get_topology_stats(),
            },
        )
    
    def quick_process(self, audio: np.ndarray) -> np.ndarray:
        """Quick collective processing."""
        result = self.process(audio, mode='light')
        return result.audio
    
    def optimize_collectively(
        self,
        audio: np.ndarray,
        target_quality: float = 0.95,
    ) -> np.ndarray:
        """Optimize using collective intelligence."""
        result = self.optimizer.optimize(audio, target_quality=target_quality)
        return result.audio
    
    def get_collective_knowledge(self) -> Dict[str, Any]:
        """Get collective knowledge."""
        return self.coordinator.get_collective_knowledge()
    
    def evolve_collective(self):
        """Evolve the collective."""
        self.learner.evolve_knowledge()
        self.emergent.evolve_behaviors()
        self.knowledge_sharing.share_top_performers(self.coordinator.agents)
        
        logger.info("Collective evolved")
    
    def _calculate_quality(self, audio: np.ndarray) -> float:
        """Calculate quality score."""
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


# Global instance
_engine: Optional[CollectiveIntelligenceEngine] = None


def get_collective_engine(sr: int = 44100) -> CollectiveIntelligenceEngine:
    """Get or create global collective engine instance."""
    global _engine
    if _engine is None or _engine.sr != sr:
        _engine = CollectiveIntelligenceEngine(sr=sr)
    return _engine


def collective_process(
    audio: np.ndarray,
    sr: int = 44100,
    mode: str = 'standard',
) -> np.ndarray:
    """Convenience function for collective processing."""
    engine = get_collective_engine(sr)
    result = engine.process(audio, mode=mode)
    return result.audio

