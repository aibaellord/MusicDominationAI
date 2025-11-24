"""
Meta-Learning - Fast Adaptation
Model-Agnostic Meta-Learning (MAML) for rapid adaptation to new tracks.
"""

from __future__ import annotations

from typing import List, Dict, Any, Optional, Tuple
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from copy import deepcopy


class MAMLModel(nn.Module):
    """
    Meta-learning model for fast adaptation.
    Learns to quickly adapt to new tasks (tracks/genres).
    """
    
    def __init__(
        self,
        input_dim: int = 128,
        output_dim: int = 10,  # Processing parameters
        hidden_dims: List[int] = [256, 128, 64],
    ):
        super().__init__()
        self.input_dim = input_dim
        self.output_dim = output_dim
        
        # Build network
        layers = []
        prev_dim = input_dim
        for hidden_dim in hidden_dims:
            layers.append(nn.Linear(prev_dim, hidden_dim))
            layers.append(nn.ReLU())
            prev_dim = hidden_dim
        
        # Output layer
        layers.append(nn.Linear(prev_dim, output_dim))
        
        self.network = nn.Sequential(*layers)
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Forward pass"""
        return self.network(x)
    
    def clone(self) -> 'MAMLModel':
        """Create a copy of the model"""
        return deepcopy(self)


class MAMLOptimizer:
    """
    Model-Agnostic Meta-Learning optimizer.
    Learns to quickly adapt to new tasks with few gradient steps.
    """
    
    def __init__(
        self,
        model: MAMLModel,
        inner_lr: float = 0.01,
        outer_lr: float = 0.001,
        inner_steps: int = 1,
        device: Optional[str] = None,
    ):
        self.model = model
        self.inner_lr = inner_lr
        self.outer_lr = outer_lr
        self.inner_steps = inner_steps
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        
        self.model.to(self.device)
        self.outer_optimizer = optim.Adam(self.model.parameters(), lr=outer_lr)
    
    def adapt(
        self,
        support_set: List[Tuple[torch.Tensor, torch.Tensor]],
        num_steps: Optional[int] = None,
    ) -> MAMLModel:
        """
        Adapt model to support set with few gradient steps.
        
        Args:
            support_set: List of (input, target) pairs for adaptation
            num_steps: Number of adaptation steps (default: inner_steps)
            
        Returns:
            Adapted model
        """
        num_steps = num_steps or self.inner_steps
        
        # Clone model for adaptation
        adapted_model = self.model.clone()
        adapted_model.to(self.device)
        
        # Inner loop: adapt to support set
        inner_optimizer = optim.SGD(adapted_model.parameters(), lr=self.inner_lr)
        
        for step in range(num_steps):
            inner_optimizer.zero_grad()
            
            # Compute loss on support set
            total_loss = 0.0
            for x, y in support_set:
                x = x.to(self.device)
                y = y.to(self.device)
                pred = adapted_model(x)
                loss = nn.MSELoss()(pred, y)
                total_loss += loss
            
            total_loss = total_loss / len(support_set)
            total_loss.backward()
            inner_optimizer.step()
        
        return adapted_model
    
    def meta_update(
        self,
        tasks: List[List[Tuple[torch.Tensor, torch.Tensor]]],
    ):
        """
        Meta-update: learn to adapt quickly.
        
        Args:
            tasks: List of tasks, each task is a list of (input, target) pairs
        """
        self.outer_optimizer.zero_grad()
        
        meta_loss = 0.0
        
        for task in tasks:
            # Split into support and query sets
            split_idx = len(task) // 2
            support_set = task[:split_idx]
            query_set = task[split_idx:]
            
            # Adapt to support set
            adapted_model = self.adapt(support_set)
            
            # Evaluate on query set
            query_loss = 0.0
            for x, y in query_set:
                x = x.to(self.device)
                y = y.to(self.device)
                pred = adapted_model(x)
                loss = nn.MSELoss()(pred, y)
                query_loss += loss
            
            meta_loss += query_loss / len(query_set)
        
        meta_loss = meta_loss / len(tasks)
        meta_loss.backward()
        self.outer_optimizer.step()
        
        return meta_loss.item()


class FewShotLearner:
    """
    Few-shot learning for rapid adaptation to new genres/styles.
    """
    
    def __init__(
        self,
        model: Optional[MAMLModel] = None,
        device: Optional[str] = None,
    ):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        
        if model is None:
            self.model = MAMLModel().to(self.device)
        else:
            self.model = model.to(self.device)
        
        self.maml = MAMLOptimizer(self.model, device=self.device)
    
    def adapt_to_genre(
        self,
        genre_examples: List[Dict[str, Any]],
        num_steps: int = 5,
    ) -> MAMLModel:
        """
        Quickly adapt to new genre with few examples.
        
        Args:
            genre_examples: List of example configurations for the genre
            num_steps: Number of adaptation steps
            
        Returns:
            Adapted model
        """
        # Convert examples to support set
        support_set = []
        for example in genre_examples:
            # Extract features
            features = self._extract_features(example)
            # Extract target (optimal parameters)
            target = self._extract_target(example)
            
            features_tensor = torch.from_numpy(features).float()
            target_tensor = torch.from_numpy(target).float()
            
            support_set.append((features_tensor, target_tensor))
        
        # Adapt
        adapted_model = self.maml.adapt(support_set, num_steps=num_steps)
        
        return adapted_model
    
    def _extract_features(self, example: Dict[str, Any]) -> np.ndarray:
        """Extract features from example"""
        features = []
        
        # Audio features
        features.append(example.get('quality_score', 0.5))
        emotion = example.get('emotion_seed', [0.5, 0.5, 0.5, 0.5])
        if isinstance(emotion, list):
            features.extend(emotion)
        else:
            features.extend(emotion.flatten()[:4])
        
        # Pad to fixed size
        feature_dim = 128
        feature_array = np.array(features, dtype=np.float32)
        if len(feature_array) < feature_dim:
            feature_array = np.pad(feature_array, (0, feature_dim - len(feature_array)))
        else:
            feature_array = feature_array[:feature_dim]
        
        return feature_array
    
    def _extract_target(self, example: Dict[str, Any]) -> np.ndarray:
        """Extract target parameters from example"""
        # Optimal processing parameters
        target = [
            example.get('mix_gain', 0.0),
            example.get('comp_ratio', 2.0),
            example.get('comp_threshold', -12.0),
            example.get('fractal_eq_scale', 0.5),
            example.get('reverb_wet', 0.2),
            example.get('delay_feedback', 0.3),
            example.get('target_lufs', -14.0),
            example.get('eq_bands_count', 5),
            example.get('modulation_rate', 1.0),
            example.get('saturation_amount', 0.3),
        ]
        
        return np.array(target, dtype=np.float32)
    
    def predict_optimal_params(
        self,
        audio_features: Dict[str, Any],
        adapted_model: Optional[MAMLModel] = None,
    ) -> Dict[str, float]:
        """
        Predict optimal processing parameters.
        
        Args:
            audio_features: Audio features
            adapted_model: Optional adapted model (uses base model if None)
            
        Returns:
            Optimal processing parameters
        """
        model = adapted_model if adapted_model is not None else self.model
        model.eval()
        
        # Extract features
        features = self._extract_features(audio_features)
        features_tensor = torch.from_numpy(features).float().unsqueeze(0).to(self.device)
        
        # Predict
        with torch.no_grad():
            params_tensor = model(features_tensor)
            params = params_tensor[0].cpu().numpy()
        
        # Convert to dict
        param_names = [
            'mix_gain', 'comp_ratio', 'comp_threshold', 'fractal_eq_scale',
            'reverb_wet', 'delay_feedback', 'target_lufs', 'eq_bands_count',
            'modulation_rate', 'saturation_amount',
        ]
        
        return dict(zip(param_names, params.tolist()))

