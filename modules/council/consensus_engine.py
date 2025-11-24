"""
Multi-Agent Council
Expert agents (Mix, Master, Emotion, Commercial, Listener) debate each render.
Governance algorithm weighs votes by historical accuracy.
Output = consensus of specialized intelligences.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np


class AgentVote:
    """Represents a vote from an agent."""
    
    def __init__(
        self,
        agent_name: str,
        decision: str,
        confidence: float,
        reasoning: str,
    ):
        self.agent_name = agent_name
        self.decision = decision  # "approve", "reject", "modify"
        self.confidence = confidence  # 0-1
        self.reasoning = reasoning
        self.historical_accuracy = 1.0  # Will be updated based on performance


class AgentCouncil:
    """
    Multi-agent council for consensus decision-making.
    """
    
    def __init__(self):
        self.agents = {
            "mix": {"accuracy": 1.0, "weight": 1.0},
            "master": {"accuracy": 1.0, "weight": 1.0},
            "emotion": {"accuracy": 1.0, "weight": 1.0},
            "commercial": {"accuracy": 1.0, "weight": 1.0},
            "listener": {"accuracy": 1.0, "weight": 1.0},
        }
        self.vote_history = []
    
    def mix_agent_vote(
        self,
        audio_features: Dict,
        processing_params: Dict,
    ) -> AgentVote:
        """
        Mix agent evaluates mixing quality.
        
        Args:
            audio_features: Audio features
            processing_params: Processing parameters
            
        Returns:
            Agent vote
        """
        # Evaluate mixing quality
        score = 0.5  # Placeholder
        
        # Check balance, clarity, etc.
        dynamic_range = audio_features.get("dynamic_range", 12.0)
        if 8.0 <= dynamic_range <= 15.0:
            score += 0.2
        
        spectral_centroid = audio_features.get("spectral_centroid", 2000.0)
        if 1500.0 <= spectral_centroid <= 4000.0:
            score += 0.2
        
        # Check compression
        comp_ratio = processing_params.get("compression_ratio", 2.5)
        if 2.0 <= comp_ratio <= 4.0:
            score += 0.1
        
        decision = "approve" if score > 0.6 else "modify" if score > 0.4 else "reject"
        confidence = min(score, 1.0)
        
        return AgentVote(
            agent_name="mix",
            decision=decision,
            confidence=confidence,
            reasoning=f"Mixing quality score: {score:.2f}",
        )
    
    def master_agent_vote(
        self,
        audio_features: Dict,
        processing_params: Dict,
    ) -> AgentVote:
        """
        Master agent evaluates mastering quality.
        
        Args:
            audio_features: Audio features
            processing_params: Processing parameters
            
        Returns:
            Agent vote
        """
        score = 0.5
        
        # Check LUFS
        lufs = audio_features.get("lufs", -14.0)
        if -16.0 <= lufs <= -12.0:
            score += 0.3
        
        # Check true peak
        true_peak = audio_features.get("true_peak", -0.1)
        if true_peak <= -0.1:
            score += 0.2
        
        decision = "approve" if score > 0.6 else "modify" if score > 0.4 else "reject"
        confidence = min(score, 1.0)
        
        return AgentVote(
            agent_name="master",
            decision=decision,
            confidence=confidence,
            reasoning=f"Mastering quality score: {score:.2f}",
        )
    
    def emotion_agent_vote(
        self,
        emotion_features: Dict,
        target_emotion: Optional[Dict] = None,
    ) -> AgentVote:
        """
        Emotion agent evaluates emotional coherence.
        
        Args:
            emotion_features: Emotion features
            target_emotion: Optional target emotion
            
        Returns:
            Agent vote
        """
        score = 0.5
        
        # Check emotion balance
        valence = emotion_features.get("valence", 0.5)
        arousal = emotion_features.get("arousal", 0.5)
        tension = emotion_features.get("tension", 0.5)
        
        # Emotion should be coherent (not all extremes)
        if 0.2 <= valence <= 0.8 and 0.2 <= arousal <= 0.8:
            score += 0.3
        
        # Check against target if provided
        if target_emotion:
            target_valence = target_emotion.get("valence", 0.5)
            target_arousal = target_emotion.get("arousal", 0.5)
            
            valence_match = 1.0 - abs(valence - target_valence)
            arousal_match = 1.0 - abs(arousal - target_arousal)
            
            score += (valence_match + arousal_match) * 0.2
        
        decision = "approve" if score > 0.6 else "modify" if score > 0.4 else "reject"
        confidence = min(score, 1.0)
        
        return AgentVote(
            agent_name="emotion",
            decision=decision,
            confidence=confidence,
            reasoning=f"Emotion coherence score: {score:.2f}",
        )
    
    def commercial_agent_vote(
        self,
        hit_score: float,
        market_features: Dict,
    ) -> AgentVote:
        """
        Commercial agent evaluates market potential.
        
        Args:
            hit_score: Hit score from market oracle
            market_features: Market features
            
        Returns:
            Agent vote
        """
        score = hit_score
        
        decision = "approve" if score > 0.7 else "modify" if score > 0.5 else "reject"
        confidence = score
        
        return AgentVote(
            agent_name="commercial",
            decision=decision,
            confidence=confidence,
            reasoning=f"Commercial potential: {score:.2f}",
        )
    
    def listener_agent_vote(
        self,
        engagement_score: float,
        listener_feedback: Optional[Dict] = None,
    ) -> AgentVote:
        """
        Listener agent evaluates listener appeal.
        
        Args:
            engagement_score: Engagement score
            listener_feedback: Optional listener feedback
            
        Returns:
            Agent vote
        """
        score = engagement_score
        
        if listener_feedback:
            # Incorporate feedback
            feedback_score = listener_feedback.get("rating", 0.5)
            score = (score + feedback_score) / 2.0
        
        decision = "approve" if score > 0.6 else "modify" if score > 0.4 else "reject"
        confidence = score
        
        return AgentVote(
            agent_name="listener",
            decision=decision,
            confidence=confidence,
            reasoning=f"Listener appeal: {score:.2f}",
        )
    
    def debate_render(
        self,
        audio_features: Dict,
        emotion_features: Dict,
        processing_params: Dict,
        hit_score: float = 0.5,
        engagement_score: float = 0.5,
        target_emotion: Optional[Dict] = None,
        listener_feedback: Optional[Dict] = None,
    ) -> Dict:
        """
        All agents debate a render and reach consensus.
        
        Args:
            audio_features: Audio features
            emotion_features: Emotion features
            processing_params: Processing parameters
            hit_score: Hit score
            engagement_score: Engagement score
            target_emotion: Optional target emotion
            listener_feedback: Optional listener feedback
            
        Returns:
            Consensus decision
        """
        # Collect votes
        votes = []
        
        votes.append(self.mix_agent_vote(audio_features, processing_params))
        votes.append(self.master_agent_vote(audio_features, processing_params))
        votes.append(self.emotion_agent_vote(emotion_features, target_emotion))
        votes.append(self.commercial_agent_vote(hit_score, {}))
        votes.append(self.listener_agent_vote(engagement_score, listener_feedback))
        
        # Weight votes by historical accuracy
        weighted_scores = {}
        total_weight = 0.0
        
        for vote in votes:
            agent_info = self.agents[vote.agent_name]
            weight = agent_info["weight"] * agent_info["accuracy"]
            total_weight += weight
            
            # Convert decision to score
            if vote.decision == "approve":
                decision_score = 1.0
            elif vote.decision == "modify":
                decision_score = 0.5
            else:  # reject
                decision_score = 0.0
            
            # Weighted score
            weighted_score = decision_score * vote.confidence * weight
            
            if vote.decision not in weighted_scores:
                weighted_scores[vote.decision] = 0.0
            weighted_scores[vote.decision] += weighted_score
        
        # Normalize
        if total_weight > 0:
            for decision in weighted_scores:
                weighted_scores[decision] /= total_weight
        
        # Determine consensus
        if weighted_scores.get("approve", 0.0) > 0.6:
            consensus = "approve"
        elif weighted_scores.get("modify", 0.0) > 0.4:
            consensus = "modify"
        else:
            consensus = "reject"
        
        # Store vote history
        self.vote_history.append({
            "votes": [vote.__dict__ for vote in votes],
            "consensus": consensus,
            "weighted_scores": weighted_scores,
        })
        
        return {
            "consensus": consensus,
            "votes": [
                {
                    "agent": vote.agent_name,
                    "decision": vote.decision,
                    "confidence": vote.confidence,
                    "reasoning": vote.reasoning,
                }
                for vote in votes
            ],
            "weighted_scores": weighted_scores,
        }
    
    def update_agent_accuracy(
        self,
        agent_name: str,
        was_correct: bool,
    ):
        """
        Update agent historical accuracy.
        
        Args:
            agent_name: Agent name
            was_correct: Whether agent's decision was correct
        """
        if agent_name in self.agents:
            # Exponential moving average
            alpha = 0.1
            current_accuracy = self.agents[agent_name]["accuracy"]
            new_accuracy = alpha * (1.0 if was_correct else 0.0) + (1.0 - alpha) * current_accuracy
            self.agents[agent_name]["accuracy"] = new_accuracy
            
            # Update weight based on accuracy
            self.agents[agent_name]["weight"] = new_accuracy

