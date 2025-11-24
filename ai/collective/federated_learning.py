"""
Collective Intelligence Feedback Loop
Federated learning with differential privacy for global model refinement.
Anonymous metrics contribution without sharing audio data.
"""

from __future__ import annotations

import json
import os
from typing import Dict, List, Optional, Tuple

import numpy as np
import torch
import torch.nn as nn


class FederatedAggregator:
    """
    Federated learning aggregator using FedAvg (Federated Averaging).
    """
    
    def __init__(
        self,
        model: nn.Module,
        privacy_budget: float = 1.0,
        clip_norm: float = 1.0,
    ):
        """
        Args:
            model: PyTorch model to aggregate
            privacy_budget: Privacy budget (epsilon) for differential privacy
            clip_norm: Gradient clipping norm
        """
        self.model = model
        self.privacy_budget = privacy_budget
        self.clip_norm = clip_norm
        self.client_updates = []
        self.client_weights = []
    
    def add_client_update(
        self,
        parameters: Dict[str, torch.Tensor],
        weight: float = 1.0,
    ):
        """
        Add client parameter update.
        
        Args:
            parameters: Dictionary of parameter updates
            weight: Weight for this client (e.g., number of samples)
        """
        # Clip gradients for privacy
        clipped_params = {}
        for name, param in parameters.items():
            norm = torch.norm(param)
            if norm > self.clip_norm:
                param = param * (self.clip_norm / norm)
            clipped_params[name] = param
        
        self.client_updates.append(clipped_params)
        self.client_weights.append(weight)
    
    def aggregate(self) -> Dict[str, torch.Tensor]:
        """
        Aggregate client updates using FedAvg.
        
        Returns:
            Aggregated parameter updates
        """
        if len(self.client_updates) == 0:
            return {}
        
        # Normalize weights
        total_weight = sum(self.client_weights)
        weights = [w / total_weight for w in self.client_weights]
        
        # Initialize aggregated parameters
        aggregated = {}
        for name in self.client_updates[0].keys():
            aggregated[name] = torch.zeros_like(self.client_updates[0][name])
        
        # Weighted average
        for update, weight in zip(self.client_updates, weights):
            for name, param in update.items():
                aggregated[name] += param * weight
        
        # Add differential privacy noise
        if self.privacy_budget > 0:
            noise_scale = self.clip_norm / self.privacy_budget
            for name in aggregated.keys():
                noise = torch.normal(
                    mean=0.0,
                    std=noise_scale,
                    size=aggregated[name].shape,
                    device=aggregated[name].device,
                )
                aggregated[name] += noise
        
        # Clear client updates
        self.client_updates = []
        self.client_weights = []
        
        return aggregated
    
    def apply_updates(self, aggregated: Dict[str, torch.Tensor], lr: float = 0.01):
        """
        Apply aggregated updates to model.
        
        Args:
            aggregated: Aggregated parameter updates
            lr: Learning rate
        """
        with torch.no_grad():
            for name, param in self.model.named_parameters():
                if name in aggregated:
                    param.data += aggregated[name] * lr


class CollectiveIntelligence:
    """
    Collective intelligence system for federated learning.
    """
    
    def __init__(
        self,
        model_path: Optional[str] = None,
        share_learning: bool = True,
    ):
        """
        Args:
            model_path: Path to global model
            share_learning: Whether to share learning (opt-in)
        """
        self.model_path = model_path or "models/collective_model.pt"
        self.share_learning = share_learning
        self.metrics_history = []
    
    def contribute_metrics(
        self,
        engagement_score: float,
        emotion_balance: Dict[str, float],
        processing_params: Dict,
        anonymize: bool = True,
    ) -> Dict:
        """
        Contribute metrics to collective pool.
        
        Args:
            engagement_score: Engagement score (0-1)
            emotion_balance: Emotion balance metrics
            processing_params: Processing parameters used
            anonymize: Whether to anonymize data
            
        Returns:
            Contribution record (anonymized)
        """
        if not self.share_learning:
            return {}
        
        # Anonymize processing parameters
        if anonymize:
            # Remove identifying information
            anonymized_params = {}
            for key, value in processing_params.items():
                if isinstance(value, (int, float)):
                    # Round to reduce precision
                    anonymized_params[key] = round(value, 2)
                elif isinstance(value, str):
                    # Hash string values
                    anonymized_params[key] = hash(value) % 1000
                else:
                    anonymized_params[key] = None
        else:
            anonymized_params = processing_params
        
        contribution = {
            "engagement_score": round(engagement_score, 4),
            "emotion_balance": {k: round(v, 4) for k, v in emotion_balance.items()},
            "processing_params": anonymized_params,
            "timestamp": None,  # Would add timestamp in production
        }
        
        self.metrics_history.append(contribution)
        return contribution
    
    def get_collective_insights(
        self,
        processing_params: Dict,
        top_k: int = 10,
    ) -> List[Dict]:
        """
        Get collective insights for given processing parameters.
        
        Args:
            processing_params: Current processing parameters
            top_k: Number of top insights to return
            
        Returns:
            List of insights (similar parameter combinations and their results)
        """
        if len(self.metrics_history) == 0:
            return []
        
        # Find similar parameter combinations
        similarities = []
        for record in self.metrics_history:
            similarity = self._compute_similarity(
                processing_params,
                record.get("processing_params", {}),
            )
            similarities.append((similarity, record))
        
        # Sort by similarity
        similarities.sort(key=lambda x: x[0], reverse=True)
        
        # Return top-k insights
        insights = []
        for similarity, record in similarities[:top_k]:
            insights.append({
                "similarity": similarity,
                "engagement_score": record.get("engagement_score", 0.0),
                "emotion_balance": record.get("emotion_balance", {}),
                "processing_params": record.get("processing_params", {}),
            })
        
        return insights
    
    def _compute_similarity(
        self,
        params1: Dict,
        params2: Dict,
    ) -> float:
        """
        Compute similarity between parameter sets.
        
        Args:
            params1: First parameter set
            params2: Second parameter set
            
        Returns:
            Similarity score (0-1)
        """
        if not params1 or not params2:
            return 0.0
        
        # Compute cosine similarity of parameter vectors
        keys = set(params1.keys()) & set(params2.keys())
        if len(keys) == 0:
            return 0.0
        
        vec1 = []
        vec2 = []
        for key in keys:
            val1 = params1[key]
            val2 = params2[key]
            
            if isinstance(val1, (int, float)) and isinstance(val2, (int, float)):
                vec1.append(float(val1))
                vec2.append(float(val2))
        
        if len(vec1) == 0:
            return 0.0
        
        vec1 = np.array(vec1)
        vec2 = np.array(vec2)
        
        # Normalize
        norm1 = np.linalg.norm(vec1)
        norm2 = np.linalg.norm(vec2)
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        vec1 = vec1 / norm1
        vec2 = vec2 / norm2
        
        # Cosine similarity
        similarity = np.dot(vec1, vec2)
        return float(np.clip(similarity, 0.0, 1.0))
    
    def update_global_model(
        self,
        model: nn.Module,
        client_updates: List[Tuple[Dict[str, torch.Tensor], float]],
        privacy_budget: float = 1.0,
    ):
        """
        Update global model with federated learning.
        
        Args:
            model: Global model
            client_updates: List of (parameter_updates, weight) tuples
            privacy_budget: Privacy budget for differential privacy
        """
        aggregator = FederatedAggregator(
            model,
            privacy_budget=privacy_budget,
        )
        
        # Add client updates
        for params, weight in client_updates:
            aggregator.add_client_update(params, weight)
        
        # Aggregate
        aggregated = aggregator.aggregate()
        
        # Apply updates
        aggregator.apply_updates(aggregated, lr=0.01)
    
    def save_metrics(self, path: Optional[str] = None):
        """Save metrics history to file."""
        if path is None:
            path = "data/collective_metrics.json"
        
        os.makedirs(os.path.dirname(path), exist_ok=True)
        
        with open(path, 'w') as f:
            json.dump(self.metrics_history, f, indent=2)
    
    def load_metrics(self, path: Optional[str] = None):
        """Load metrics history from file."""
        if path is None:
            path = "data/collective_metrics.json"
        
        if os.path.exists(path):
            with open(path, 'r') as f:
                self.metrics_history = json.load(f)


def check_share_learning_enabled() -> bool:
    """Check if share_learning is enabled in user rules."""
    try:
        import json
        user_rules_path = "configs/user_rules.json"
        if os.path.exists(user_rules_path):
            with open(user_rules_path, 'r') as f:
                rules = json.load(f)
                return rules.get("share_learning", False)
    except Exception:
        pass
    
    return False

