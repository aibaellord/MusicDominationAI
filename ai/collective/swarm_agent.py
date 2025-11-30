"""
Swarm Agent
Individual agent in the swarm intelligence network.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
import logging

logger = logging.getLogger(__name__)


@dataclass
class AgentKnowledge:
    """Knowledge held by an agent."""
    processing_rules: Dict[str, float]
    quality_preferences: Dict[str, float]
    learned_patterns: List[np.ndarray]
    experience_count: int = 0


@dataclass
class AgentState:
    """Current state of an agent."""
    agent_id: str
    is_active: bool
    current_task: Optional[str]
    quality_score: float
    knowledge: AgentKnowledge


class SwarmAgent:
    """
    Individual agent in the swarm.
    
    Each agent:
    - Processes audio independently
    - Learns from experience
    - Communicates with other agents
    - Adapts based on collective knowledge
    """
    
    def __init__(self, agent_id: str, sr: int = 44100):
        """Initialize swarm agent."""
        self.agent_id = agent_id
        self.sr = sr
        
        # Agent knowledge
        self.knowledge = AgentKnowledge(
            processing_rules={
                'brightness': 0.5,
                'warmth': 0.5,
                'dynamics': 0.5,
                'clarity': 0.5,
            },
            quality_preferences={
                'phase_coherence': 0.9,
                'harmonic_balance': 0.8,
                'dynamic_range': 0.7,
            },
            learned_patterns=[],
        )
        
        # State
        self.is_active = True
        self.current_task = None
        self.quality_score = 0.5
        self.experience = []
        
        logger.debug(f"SwarmAgent {agent_id} initialized")
    
    def process(self, audio: np.ndarray) -> np.ndarray:
        """Process audio with agent's knowledge."""
        processed = audio.copy()
        
        # Apply processing rules
        processed = self._apply_brightness(processed, self.knowledge.processing_rules['brightness'])
        processed = self._apply_warmth(processed, self.knowledge.processing_rules['warmth'])
        processed = self._apply_dynamics(processed, self.knowledge.processing_rules['dynamics'])
        processed = self._apply_clarity(processed, self.knowledge.processing_rules['clarity'])
        
        # Learn from result
        self._learn_from_result(audio, processed)
        
        return processed.astype(np.float32)
    
    def evaluate_quality(self, audio: np.ndarray) -> float:
        """Evaluate quality of audio."""
        scores = []
        
        # Phase coherence
        fft = np.fft.rfft(audio)
        phase = np.angle(fft)
        phase_diff = np.diff(phase)
        coherence = 1.0 - min(1.0, np.std(phase_diff) / np.pi)
        scores.append(coherence * self.knowledge.quality_preferences['phase_coherence'])
        
        # Dynamic range
        peak = np.max(np.abs(audio))
        rms = np.sqrt(np.mean(audio ** 2))
        dr = peak / (rms + 1e-10)
        dr_score = min(1.0, dr / 10)
        scores.append(dr_score * self.knowledge.quality_preferences['dynamic_range'])
        
        return np.mean(scores)
    
    def share_knowledge(self, other_agents: List['SwarmAgent']):
        """Share knowledge with other agents."""
        for agent in other_agents:
            if agent.agent_id != self.agent_id:
                agent.receive_knowledge(self.knowledge)
    
    def receive_knowledge(self, knowledge: AgentKnowledge):
        """Receive knowledge from another agent."""
        # Blend with own knowledge
        blend_factor = 0.1
        
        for key in self.knowledge.processing_rules:
            if key in knowledge.processing_rules:
                self.knowledge.processing_rules[key] = (
                    (1 - blend_factor) * self.knowledge.processing_rules[key] +
                    blend_factor * knowledge.processing_rules[key]
                )
    
    def receive_collective_knowledge(self, collective_knowledge: Dict[str, Any]):
        """Receive knowledge from collective."""
        if 'processing_rules' in collective_knowledge:
            for key, value in collective_knowledge['processing_rules'].items():
                if key in self.knowledge.processing_rules:
                    self.knowledge.processing_rules[key] = (
                        0.7 * self.knowledge.processing_rules[key] +
                        0.3 * value
                    )
    
    def get_state(self) -> AgentState:
        """Get current agent state."""
        return AgentState(
            agent_id=self.agent_id,
            is_active=self.is_active,
            current_task=self.current_task,
            quality_score=self.quality_score,
            knowledge=self.knowledge,
        )
    
    def _apply_brightness(self, audio: np.ndarray, amount: float) -> np.ndarray:
        """Apply brightness adjustment."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        boost = 1 + (amount - 0.5) * 0.4 * np.clip((freqs - 3000) / 3000, 0, 1)
        fft = fft * boost
        
        return np.fft.irfft(fft, len(audio))
    
    def _apply_warmth(self, audio: np.ndarray, amount: float) -> np.ndarray:
        """Apply warmth adjustment."""
        if amount > 0.5:
            drive = 1 + (amount - 0.5) * 0.5
            return np.tanh(audio * drive) / np.tanh(drive)
        return audio
    
    def _apply_dynamics(self, audio: np.ndarray, amount: float) -> np.ndarray:
        """Apply dynamics adjustment."""
        if amount > 0.5:
            # Expand
            threshold = 0.3
            ratio = 1 + (amount - 0.5) * 0.5
            above = np.abs(audio) > threshold
            result = audio.copy()
            result[above] = np.sign(audio[above]) * (
                threshold + (np.abs(audio[above]) - threshold) * ratio
            )
            return np.clip(result, -1, 1)
        return audio
    
    def _apply_clarity(self, audio: np.ndarray, amount: float) -> np.ndarray:
        """Apply clarity adjustment."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Presence boost for clarity
        boost = 1 + (amount - 0.5) * 0.3 * np.exp(-((freqs - 3500) / 1500) ** 2)
        fft = fft * boost
        
        return np.fft.irfft(fft, len(audio))
    
    def _learn_from_result(self, original: np.ndarray, processed: np.ndarray):
        """Learn from processing result."""
        # Evaluate quality improvement
        original_quality = self.evaluate_quality(original)
        processed_quality = self.evaluate_quality(processed)
        
        # Update quality score
        self.quality_score = processed_quality
        
        # Store experience
        self.experience.append({
            'original_quality': original_quality,
            'processed_quality': processed_quality,
            'improvement': processed_quality - original_quality,
        })
        
        # Update knowledge based on experience
        if len(self.experience) >= 10:
            self._update_knowledge_from_experience()
    
    def _update_knowledge_from_experience(self):
        """Update knowledge based on accumulated experience."""
        recent = self.experience[-10:]
        avg_improvement = np.mean([e['improvement'] for e in recent])
        
        # If improving, reinforce current rules
        if avg_improvement > 0:
            for key in self.knowledge.processing_rules:
                self.knowledge.processing_rules[key] = np.clip(
                    self.knowledge.processing_rules[key] * 1.01, 0, 1
                )
        else:
            # Try different rules
            for key in self.knowledge.processing_rules:
                self.knowledge.processing_rules[key] = np.random.uniform(0.3, 0.7)
        
        self.knowledge.experience_count = len(self.experience)

