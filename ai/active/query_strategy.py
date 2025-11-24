"""
Active Learning - Intelligent Query Strategies
Intelligently select which configurations to evaluate for 10x faster optimization.
"""

from __future__ import annotations

from typing import List, Dict, Any, Optional
import numpy as np
from abc import ABC, abstractmethod


class QueryStrategy(ABC):
    """Base class for active learning query strategies"""
    
    @abstractmethod
    def query(
        self,
        candidates: List[Dict[str, Any]],
        model_predictions: Optional[List[float]] = None,
        model_uncertainties: Optional[List[float]] = None,
        n: int = 1,
    ) -> List[int]:
        """
        Select which candidates to evaluate.
        
        Args:
            candidates: List of candidate configurations
            model_predictions: Model predictions for candidates (if available)
            model_uncertainties: Model uncertainties for candidates (if available)
            n: Number of candidates to select
            
        Returns:
            Indices of selected candidates
        """
        pass


class UncertaintySampling(QueryStrategy):
    """
    Select candidates with highest uncertainty.
    Explores regions where model is uncertain.
    """
    
    def query(
        self,
        candidates: List[Dict[str, Any]],
        model_predictions: Optional[List[float]] = None,
        model_uncertainties: Optional[List[float]] = None,
        n: int = 1,
    ) -> List[int]:
        """Select candidates with highest uncertainty"""
        if model_uncertainties is None:
            # Fallback: random selection
            return np.random.choice(len(candidates), size=min(n, len(candidates)), replace=False).tolist()
        
        # Select top N by uncertainty
        uncertainties = np.array(model_uncertainties)
        top_indices = np.argsort(uncertainties)[-n:][::-1]
        return top_indices.tolist()


class DiversitySampling(QueryStrategy):
    """
    Select diverse candidates.
    Ensures exploration of different regions of parameter space.
    """
    
    def __init__(self, distance_metric: str = "euclidean"):
        self.distance_metric = distance_metric
    
    def _config_to_vector(self, config: Dict[str, Any]) -> np.ndarray:
        """Convert config to feature vector"""
        keys = [
            "mix_gain", "comp_ratio", "comp_threshold",
            "fractal_eq_scale", "reverb_wet", "delay_feedback",
            "target_lufs", "multiband", "eq_bands_count", "modulation_rate"
        ]
        vec = []
        for key in keys:
            val = config.get(key, 0.0)
            if isinstance(val, (list, dict)):
                vec.append(float(len(val)))
            else:
                vec.append(float(val))
        return np.array(vec, dtype=np.float32)
    
    def query(
        self,
        candidates: List[Dict[str, Any]],
        model_predictions: Optional[List[float]] = None,
        model_uncertainties: Optional[List[float]] = None,
        n: int = 1,
    ) -> List[int]:
        """Select diverse candidates using farthest-first traversal"""
        if len(candidates) <= n:
            return list(range(len(candidates)))
        
        # Convert to vectors
        vectors = np.array([self._config_to_vector(c) for c in candidates])
        
        # Normalize
        vectors = (vectors - vectors.mean(axis=0)) / (vectors.std(axis=0) + 1e-10)
        
        # Farthest-first traversal
        selected = [0]  # Start with first candidate
        distances = np.linalg.norm(vectors - vectors[0], axis=1)
        
        for _ in range(n - 1):
            # Find farthest from all selected
            min_distances = np.min([np.linalg.norm(vectors - vectors[i], axis=1) for i in selected], axis=0)
            farthest = np.argmax(min_distances)
            selected.append(int(farthest))
        
        return selected


class ExpectedImprovement(QueryStrategy):
    """
    Select candidates with highest expected improvement.
    Balances exploration and exploitation.
    """
    
    def __init__(self, best_score: float = 0.0, exploration_weight: float = 0.1):
        self.best_score = best_score
        self.exploration_weight = exploration_weight
    
    def query(
        self,
        candidates: List[Dict[str, Any]],
        model_predictions: Optional[List[float]] = None,
        model_uncertainties: Optional[List[float]] = None,
        n: int = 1,
    ) -> List[int]:
        """Select candidates with highest expected improvement"""
        if model_predictions is None or model_uncertainties is None:
            # Fallback: uncertainty sampling
            strategy = UncertaintySampling()
            return strategy.query(candidates, model_predictions, model_uncertainties, n)
        
        predictions = np.array(model_predictions)
        uncertainties = np.array(model_uncertainties)
        
        # Expected improvement: EI(x) = (μ(x) - best) * Φ(Z) + σ(x) * φ(Z)
        # where Z = (μ(x) - best) / σ(x)
        mu = predictions
        sigma = uncertainties + 1e-10  # Avoid division by zero
        
        Z = (mu - self.best_score) / sigma
        
        # Cumulative and probability density functions (approximated)
        from scipy.stats import norm
        phi = norm.pdf(Z)
        Phi = norm.cdf(Z)
        
        ei = (mu - self.best_score) * Phi + sigma * phi
        
        # Add exploration bonus
        ei = ei + self.exploration_weight * sigma
        
        # Select top N
        top_indices = np.argsort(ei)[-n:][::-1]
        return top_indices.tolist()


class UpperConfidenceBound(QueryStrategy):
    """
    Upper Confidence Bound (UCB) strategy.
    Optimistic exploration of uncertain regions.
    """
    
    def __init__(self, beta: float = 2.0):
        self.beta = beta
    
    def query(
        self,
        candidates: List[Dict[str, Any]],
        model_predictions: Optional[List[float]] = None,
        model_uncertainties: Optional[List[float]] = None,
        n: int = 1,
    ) -> List[int]:
        """Select candidates with highest UCB"""
        if model_predictions is None or model_uncertainties is None:
            # Fallback: random
            return np.random.choice(len(candidates), size=min(n, len(candidates)), replace=False).tolist()
        
        predictions = np.array(model_predictions)
        uncertainties = np.array(model_uncertainties)
        
        # UCB = μ(x) + β * σ(x)
        ucb = predictions + self.beta * uncertainties
        
        # Select top N
        top_indices = np.argsort(ucb)[-n:][::-1]
        return top_indices.tolist()


class HybridStrategy(QueryStrategy):
    """
    Hybrid strategy combining multiple approaches.
    """
    
    def __init__(
        self,
        strategies: List[QueryStrategy],
        weights: Optional[List[float]] = None,
    ):
        self.strategies = strategies
        self.weights = weights or [1.0 / len(strategies)] * len(strategies)
    
    def query(
        self,
        candidates: List[Dict[str, Any]],
        model_predictions: Optional[List[float]] = None,
        model_uncertainties: Optional[List[float]] = None,
        n: int = 1,
    ) -> List[int]:
        """Combine results from multiple strategies"""
        all_selected = []
        scores = np.zeros(len(candidates))
        
        for strategy, weight in zip(self.strategies, self.weights):
            selected = strategy.query(candidates, model_predictions, model_uncertainties, n)
            for idx in selected:
                scores[idx] += weight
        
        # Select top N by combined score
        top_indices = np.argsort(scores)[-n:][::-1]
        return top_indices.tolist()


class ActiveLearner:
    """
    High-level active learning interface.
    """
    
    def __init__(
        self,
        strategy: QueryStrategy,
        initial_samples: int = 20,
    ):
        self.strategy = strategy
        self.initial_samples = initial_samples
        self.evaluated_configs: List[Dict[str, Any]] = []
        self.evaluated_scores: List[float] = []
    
    def select_candidates(
        self,
        candidate_pool: List[Dict[str, Any]],
        surrogate_model: Any,  # NeuralSurrogate or similar
        n: int = 10,
    ) -> List[Dict[str, Any]]:
        """
        Select candidates to evaluate using active learning.
        
        Args:
            candidate_pool: Pool of candidate configurations
            surrogate_model: Surrogate model for predictions
            n: Number of candidates to select
            
        Returns:
            Selected candidate configurations
        """
        if len(self.evaluated_configs) < self.initial_samples:
            # Initial random sampling
            selected_indices = np.random.choice(
                len(candidate_pool),
                size=min(n, len(candidate_pool)),
                replace=False
            ).tolist()
        else:
            # Use surrogate model for predictions
            predictions = []
            uncertainties = []
            
            for candidate in candidate_pool:
                try:
                    pred, unc = surrogate_model.predict(candidate, return_uncertainty=True)
                    predictions.append(pred)
                    uncertainties.append(unc)
                except Exception:
                    predictions.append(0.5)
                    uncertainties.append(0.5)
            
            # Use strategy to select
            selected_indices = self.strategy.query(
                candidate_pool,
                model_predictions=predictions,
                model_uncertainties=uncertainties,
                n=n,
            )
        
        return [candidate_pool[i] for i in selected_indices]
    
    def update(self, config: Dict[str, Any], score: float):
        """Update with evaluated configuration"""
        self.evaluated_configs.append(config)
        self.evaluated_scores.append(score)
    
    def get_best_score(self) -> float:
        """Get best score so far"""
        if not self.evaluated_scores:
            return 0.0
        return max(self.evaluated_scores)

