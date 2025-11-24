"""
Advanced Surrogate Models - Full Implementation
Neural-network surrogate models for audio parameter optimization.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F


class MLPSurrogate(nn.Module):
    """
    Multi-Layer Perceptron surrogate model for optimization.
    """
    
    def __init__(self, input_dim: int = 10, hidden_dims: List[int] = [64, 128, 64], dropout: float = 0.2):
        super().__init__()
        self.input_dim = input_dim
        
        # Build MLP layers
        layers = []
        prev_dim = input_dim
        for hidden_dim in hidden_dims:
            layers.append(nn.Linear(prev_dim, hidden_dim))
            layers.append(nn.ReLU())
            layers.append(nn.Dropout(dropout))
            prev_dim = hidden_dim
        
        # Output layer (single score)
        layers.append(nn.Linear(prev_dim, 1))
        
        self.mlp = nn.Sequential(*layers)
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Forward pass"""
        return self.mlp(x).squeeze(-1)


class EnsembleSurrogate:
    """
    Ensemble of surrogate models for uncertainty estimation.
    """
    
    def __init__(self, num_models: int = 5, input_dim: int = 10, hidden_dims: List[int] = [64, 128, 64]):
        self.num_models = num_models
        self.models = [MLPSurrogate(input_dim, hidden_dims) for _ in range(num_models)]
        self.input_dim = input_dim
    
    def predict(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """
        Predict mean and uncertainty (std) from ensemble.
        
        Returns:
            (mean, std)
        """
        predictions = []
        for model in self.models:
            model.eval()
            with torch.no_grad():
                pred = model(x)
                predictions.append(pred)
        
        predictions = torch.stack(predictions, dim=0)  # [num_models, batch_size]
        mean = torch.mean(predictions, dim=0)
        std = torch.std(predictions, dim=0)
        
        return mean, std


class NeuralSurrogate:
    """
    High-level neural surrogate interface for optimization.
    """
    
    def __init__(self, use_ensemble: bool = True, device: Optional[str] = None):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.use_ensemble = use_ensemble
        
        if use_ensemble:
            self.surrogate = EnsembleSurrogate(num_models=5, input_dim=10)
            for model in self.surrogate.models:
                model.to(self.device)
        else:
            self.surrogate = MLPSurrogate(input_dim=10).to(self.device)
        
        self.X: List[np.ndarray] = []
        self.y: List[float] = []
        self.trained = False
    
    def update(self, configs: List[Dict[str, Any]], scores: List[float]) -> None:
        """Update surrogate with new observations"""
        for c, s in zip(configs, scores):
            self.X.append(self._cfg_to_vec(c))
            self.y.append(float(s))
        
        # Retrain if we have enough data
        if len(self.X) >= 10:
            self._train()
    
    def _train(self, epochs: int = 100, batch_size: int = 32):
        """Train surrogate model"""
        if len(self.X) < 10:
            return
        
        X = np.array(self.X)
        y = np.array(self.y)
        
        # Normalize
        X_mean = np.mean(X, axis=0)
        X_std = np.std(X, axis=0) + 1e-8
        X_norm = (X - X_mean) / X_std
        
        y_mean = np.mean(y)
        y_std = np.std(y) + 1e-8
        y_norm = (y - y_mean) / y_std
        
        # Convert to tensors
        X_tensor = torch.from_numpy(X_norm).float().to(self.device)
        y_tensor = torch.from_numpy(y_norm).float().to(self.device)
        
        # Train
        if self.use_ensemble:
            models = self.surrogate.models
        else:
            models = [self.surrogate]
        
        for model in models:
            model.train()
            optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
            criterion = nn.MSELoss()
            
            for epoch in range(epochs):
                # Mini-batch training
                indices = np.random.permutation(len(X_tensor))
                for i in range(0, len(indices), batch_size):
                    batch_indices = indices[i:i + batch_size]
                    X_batch = X_tensor[batch_indices]
                    y_batch = y_tensor[batch_indices]
                    
                    optimizer.zero_grad()
                    pred = model(X_batch)
                    loss = criterion(pred, y_batch)
                    loss.backward()
                    optimizer.step()
        
        self.trained = True
    
    def predict(self, cfg: Dict[str, Any], return_uncertainty: bool = False) -> float:
        """
        Predict score for a configuration.
        
        Returns:
            Predicted score (and optionally uncertainty)
        """
        if not self.trained or len(self.X) < 10:
            # Fallback: return mean of observed scores
            if len(self.y) > 0:
                return float(np.mean(self.y))
            return 0.5
        
        # Convert config to vector
        x = self._cfg_to_vec(cfg)
        
        # Normalize
        X = np.array(self.X)
        X_mean = np.mean(X, axis=0)
        X_std = np.std(X, axis=0) + 1e-8
        x_norm = (x - X_mean) / X_std
        
        # Predict
        x_tensor = torch.from_numpy(x_norm).float().unsqueeze(0).to(self.device)
        
        if self.use_ensemble:
            mean, std = self.surrogate.predict(x_tensor)
            pred = mean.item()
            uncertainty = std.item()
        else:
            self.surrogate.eval()
            with torch.no_grad():
                pred_norm = self.surrogate(x_tensor).item()
            
            # Denormalize
            y = np.array(self.y)
            y_mean = np.mean(y)
            y_std = np.std(y) + 1e-8
            pred = pred_norm * y_std + y_mean
            uncertainty = 0.0
        
        if return_uncertainty:
            return pred, uncertainty
        return pred
    
    def propose_configs(self, n: int = 10, exploration_weight: float = 0.1) -> List[Dict[str, Any]]:
        """
        Propose new configurations using acquisition function (UCB).
        
        Args:
            n: Number of configurations to propose
            exploration_weight: Weight for uncertainty (exploration)
            
        Returns:
            List of proposed configurations
        """
        if not self.trained:
            # Random sampling
            return [self._random_config() for _ in range(n)]
        
        # Use Upper Confidence Bound (UCB) acquisition function
        candidates = []
        scores = []
        
        for _ in range(n * 10):  # Sample more, then select best
            cfg = self._random_config()
            pred, uncertainty = self.predict(cfg, return_uncertainty=True)
            ucb_score = pred + exploration_weight * uncertainty
            candidates.append(cfg)
            scores.append(ucb_score)
        
        # Select top N by UCB score
        top_indices = np.argsort(scores)[-n:][::-1]
        return [candidates[i] for i in top_indices]
    
    @staticmethod
    def _cfg_to_vec(cfg: Dict[str, Any]) -> np.ndarray:
        """Convert configuration dict to feature vector"""
        keys = [
            "mix_gain", "comp_ratio", "comp_threshold",
            "fractal_eq_scale", "reverb_wet", "delay_feedback",
            "target_lufs", "multiband", "eq_bands_count", "modulation_rate"
        ]
        vec = []
        for key in keys:
            val = cfg.get(key, 0.0)
            if isinstance(val, (list, dict)):
                vec.append(float(len(val)))
            else:
                vec.append(float(val))
        return np.array(vec, dtype=np.float32)
    
    def _random_config(self) -> Dict[str, Any]:
        """Generate random configuration"""
        return {
            "mix_gain": np.random.uniform(-3.0, 3.0),
            "comp_ratio": np.random.uniform(1.0, 10.0),
            "comp_threshold": np.random.uniform(-24.0, 0.0),
            "fractal_eq_scale": np.random.uniform(0.0, 1.0),
            "reverb_wet": np.random.uniform(0.0, 0.5),
            "delay_feedback": np.random.uniform(0.0, 0.7),
            "target_lufs": np.random.uniform(-20.0, -6.0),
            "multiband": np.random.choice([True, False]),
            "eq_bands_count": np.random.randint(0, 10),
            "modulation_rate": np.random.uniform(0.1, 5.0),
        }
